---
title: "Deploy Data with AWS S3 Bucket"
parent: "Deploy with Posit Connect"
grand_parent: "Share Projects with GitHub"
nav_order: 2
redirect_from:
  - /github/s3bucket.html
  - /github/s3bucket/
---

# Deploy Data with AWS S3 Bucket

Keeping large data files (`.rds`, `.fst`, `.csv`, `.sqlite`, or omics tables) out of Git repositories and deployment bundles keeps version control fast, prevents [Posit Connect](README.md) / Docker bundle bloat, and lowers per-process memory usage. Instead, data pipelines stage compact columnar files locally and sync them to **AWS S3** (or an S3-compatible on-prem endpoint such as MinIO or Ceph), while deployed apps fetch and cache only the slices they need on demand.

To keep examples concrete, this guide illustrates the pattern with the **Founder** multi-parent study suite—coordinated in [FounderTools](https://byandell-sysgen.github.io/FounderTools/) and implemented with the generic [dataStore](https://github.com/byandell/dataStore) R package plus Founder-specific store wrappers in [foundr](https://github.com/byandell-sysgen/foundr)—using `FOUNDER_*` environment variables and `<StudyPrefix>/` prefixes. Other teams and R/Shiny/Python projects can adopt the exact same design by substituting their own variable prefix (e.g., `DATASTORE_*`, `MYAPP_*`, or `QTLAPP_*`) and data-access layer.

- [Why This Pattern Helps Developers](#why-this-pattern-helps-developers)
- [1. Shared Bucket Architecture & Prefix Isolation](#1-shared-bucket-architecture--prefix-isolation)
- [2. Credentials & IAM Scoping](#2-credentials--iam-scoping)
- [3. Environment Variables Convention (`FOUNDER_*` and `AWS_*`)](#3-environment-variables-convention-founder_-and-aws_)
- [4. Setting S3 Vars by Deployment Environment](#4-setting-s3-vars-by-deployment-environment)
- [5. Syncing Data to S3 (CLI Tools & Globus File Manager)](#5-syncing-data-to-s3-cli-tools--globus-file-manager)
- [6. Caching, Prewarming & ETag Freshness](#6-caching-prewarming--etag-freshness)
- [7. Verification & Troubleshooting Runbook](#7-verification--troubleshooting-runbook)
- [Reference Implementation & Further Reading](#reference-implementation--further-reading)

---

## Why This Pattern Helps Developers

- **Lightweight Git repos & instant deployments**: App directories (`deploy/<AppName>/`) contain only code (`app.R`), dependency manifests (`manifest.json` / `renv.lock`), and small docs (`help.md`)—never multi-megabyte data files or secrets.
- **One shared bucket, many isolated apps**: Multiple studies or applications can share a single S3 bucket while staying strictly isolated by prefix (`<ProjectPrefix>/`) and read-only IAM policies.
- **Seamless `local` ↔ `s3` switching**: Developers validate newly built data stores offline with `backend=local` and deploy with `backend=s3` without changing a line of application code.
- **Reusable R implementation**: [dataStore](https://github.com/byandell/dataStore) provides a domain-agnostic reference architecture in R using `paws.storage` (per-PID S3 client), `filelock` (multi-process cache locking), `fst` + `data.table` (fast columnar reads and row-range slicing), and optional `future` / `future.apply` boot prewarming; [foundr](https://github.com/byandell-sysgen/foundr) layers Founder-specific store builders and accessors on top of it.

---

## 1. Shared Bucket Architecture & Prefix Isolation

Store each project or study under its own top-level prefix inside a shared bucket. Never hardcode bucket names, prefixes, or credentials inside package or application code—inject them via environment variables at runtime.

Illustrative prefix layout (from [FounderTools](https://byandell-sysgen.github.io/FounderTools/) / [foundr](https://github.com/byandell-sysgen/foundr) + [dataStore](https://github.com/byandell/dataStore)):

```text
s3://<SHARED_BUCKET>/
├── <StudyPrefixA>/
│   ├── manifest.csv              # Pinned: dataset registry, row counts, availability flags
│   ├── datasets.rds              # Pinned: dataset keys and display titles
│   ├── terms_index.rds           # Pinned: small UI dropdown metadata
│   ├── timetraits_index.rds      # Pinned: precomputed index metadata (optional)
│   ├── help.md                   # Pinned (optional): About tab documentation
│   └── datasets/
│       └── <DatasetName>/
│           ├── Data.fst          # Columnar data sorted by lookup key (e.g., `trait`)
│           ├── Data_rows.fst     # Sidecar index: key, .row_min, .row_max for O(1) slicing
│           ├── Signal.fst        # Summary/signal table sorted by lookup key
│           ├── Signal_rows.fst   # Sidecar index for Signal.fst
│           ├── Stats.fst         # Per-dataset statistics table
│           └── Module.rds        # Optional nested R object fetched lazily per dataset
└── <StudyPrefixB>/
    └── ...
```

### Design Principles That Generalize

1. **Pin tiny metadata for fast boot**: Fetch only a few small index files (< 1–2 MB total) at startup so the UI renders in under a second.
2. **Partition large tables by dataset + row-index sidecar**: Pair sorted `.fst` (or Parquet) files with tiny `*_rows.fst` sidecar indices so querying one item reads only its exact row range `[.row_min, .row_max]`.
3. **Support subset views without duplicating data**: Allow an optional filter variable (e.g., `FOUNDER_DATA_SUBSET=DatasetA,DatasetB`) so specialized apps can expose a subset of an existing prefix without copying files in S3.

---

## 2. Credentials & IAM Scoping

Always maintain **two separate IAM credential pairs** and never commit secrets or `.env` files to Git (see [Access Control & Secrets on Posit Connect](access.md)):

1. **Write-capable credential (for maintainers / CI data sync)**: Used locally via `aws` CLI or `rclone` to upload staged outputs (`staging/<StudyPrefix>/`) to `s3://<SHARED_BUCKET>/<StudyPrefix>/`. Stored outside Git in `~/.aws/credentials` (`%USERPROFILE%\.aws\credentials` on Windows) or `~/.config/rclone/rclone.conf` (`%APPDATA%\rclone\rclone.conf` on Windows).
2. **Read-only prefix-scoped credential (for deployed apps)**: Configured in Posit Connect **Vars** (encrypted) or a gitignored Docker `.env` file, restricted to listing and reading only `<StudyPrefix>/*`.

### Obtaining `AWS_ACCESS_KEY_ID` and `AWS_SECRET_ACCESS_KEY`

Both keys are required together as a pair for any private S3 bucket. Because `AWS_SECRET_ACCESS_KEY` is displayed only once when created (and Posit Connect masks encrypted **Vars** so they cannot be revealed later), store the pair in a password manager immediately:

- **Self-managed bucket (AWS IAM / MinIO / Ceph console)**: Create a dedicated read-only user with the policy below, then open **Security credentials → Access keys → Create access key** (*Application running outside AWS*) to generate the pair.
- **IT-managed institutional bucket**: Ask your IT admin or bucket owner for (1) the bucket name (no slashes), (2) the S3 endpoint URL (if on-prem S3/MinIO) and region, and (3) a read-only `AWS_ACCESS_KEY_ID` / `AWS_SECRET_ACCESS_KEY` pair scoped to `<StudyPrefix>/*` (or the shared bucket).
- **Globus access does not provide S3 API keys**: Logging into Globus File Manager uses institutional OAuth/Globus Auth behind the scenes. Apps talking directly to the S3 HTTP API (`paws.storage`, `boto3`, `aws` CLI) still require explicit S3 access keys.

### Read-Only IAM Policy Template

Replace `<SHARED_BUCKET>` and `<StudyPrefix>` when provisioning app credentials:

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "ListProjectPrefix",
      "Effect": "Allow",
      "Action": ["s3:ListBucket"],
      "Resource": ["arn:aws:s3:::<SHARED_BUCKET>"],
      "Condition": {
        "StringLike": {
          "s3:prefix": ["<StudyPrefix>/*"]
        }
      }
    },
    {
      "Sid": "ReadProjectObjects",
      "Effect": "Allow",
      "Action": ["s3:GetObject", "s3:HeadObject"],
      "Resource": ["arn:aws:s3:::<SHARED_BUCKET>/<StudyPrefix>/*"]
    }
  ]
}
```

---

## 3. Environment Variables Convention (`FOUNDER_*` and `AWS_*`)

Keep standard `AWS_*` credential variables (recognized by `paws.storage`, `boto3`, and `aws` CLI) alongside a clean app-specific prefix (`DATASTORE_*` by default in [dataStore](https://github.com/byandell/dataStore), configured as `FOUNDER_*` in [foundr](https://github.com/byandell-sysgen/foundr); substitute your own prefix for other projects). Parse variables once at startup, log non-secret settings for diagnostics, and **never print credentials**.

| Variable | Default | Secret? | Purpose |
| --- | --- | --- | --- |
| `FOUNDER_DATA_BACKEND` | `local` | No | `s3` for shared bucket, `local` for local staged directory. |
| `FOUNDER_DATA_ROOT` | `"."` | No | Local staging directory (used **only** when `FOUNDER_DATA_BACKEND=local`). |
| `FOUNDER_S3_BUCKET` | *(none)* | No | Shared S3 bucket name (required when `FOUNDER_DATA_BACKEND=s3`). **Must contain no `/`** — anything after a `/` belongs in `FOUNDER_S3_PREFIX`. |
| `FOUNDER_S3_PREFIX` | `""` | No | Path inside the bucket with no leading `/` and a trailing `/`, e.g., `<StudyPrefix>/` or `subpath/<StudyPrefix>/`. |
| `FOUNDER_S3_ENDPOINT` | *(AWS default)* | No | Custom HTTPS endpoint URL for MinIO / Ceph / on-prem S3. Omit for standard AWS S3. |
| `FOUNDER_S3_REGION` | `us-east-1` | No | S3 region (falls back to `AWS_DEFAULT_REGION`). |
| `FOUNDER_S3_FORCE_PATH_STYLE` | `true` | No | Set `true` for MinIO/Ceph path-style URLs; `false` for virtual-hosted AWS S3 if needed. |
| `AWS_ACCESS_KEY_ID` | *(none)* | **Yes** | Read-only IAM access key scoped to `<StudyPrefix>/*`. |
| `AWS_SECRET_ACCESS_KEY` | *(none)* | **Yes** | Read-only IAM secret key scoped to `<StudyPrefix>/*`. |
| `FOUNDER_CACHE_DIR` | `file.path(tempdir(), "foundr_cache")` | No | Local disk cache directory (`/tmp/foundr_cache` on Posit Connect; `/cache` in Docker). |
| `FOUNDER_CACHE_MAX_GB` | `10` | No | Maximum cache size in GB before LRU eviction of unpinned files. |
| `FOUNDER_ETAG_CHECK_MODE` | `on_stale` | No | Cache freshness policy: `never`, `on_stale`, or `always`. |
| `FOUNDER_ETAG_CHECK_TTL_SECONDS` | `600` | No | Re-check interval (seconds) in `on_stale` mode. |
| `FOUNDER_PREWARM` | `true` | No | Pre-fetch and pin small metadata/index files on boot (no-op in `local` mode). |
| `FOUNDER_FUTURE_WORKERS` | `4` | No | Parallel workers for S3 boot prewarming (when `future` / `future.apply` are installed). |
| `FOUNDER_DATA_SUBSET` | `""` | No | Optional comma-separated list of dataset keys to expose (empty = all datasets in `manifest.csv`). |

---

## 4. Setting S3 Vars by Deployment Environment

### A. Posit Connect (**Vars** Panel)

1. Publish the zero-data bundle (`app.R`, `manifest.json`, optional `help.md`) via git-backed publishing or `rsconnect::deployApp()`.
   *(Tip: ensure GitHub-hosted packages such as [dataStore](https://github.com/byandell/dataStore) and [foundr](https://github.com/byandell-sysgen/foundr) are installed via `pak::pak()` or `renv::install()` rather than local `R CMD INSTALL` before running `rsconnect::writeManifest()`, so `manifest.json` captures `RemoteType: github` — see [Manage Dependencies with `renv`](renv.md).)*
2. Open the content item in Posit Connect → **Vars**.
3. Configure the variables from Section 3:
   - Set `FOUNDER_DATA_BACKEND=s3`, `FOUNDER_S3_BUCKET=<SHARED_BUCKET>`, `FOUNDER_S3_PREFIX=<StudyPrefix>/`, `FOUNDER_CACHE_DIR=/tmp/foundr_cache`, `FOUNDER_ETAG_CHECK_MODE=on_stale`.
   - Set `FOUNDER_S3_ENDPOINT` and `FOUNDER_S3_FORCE_PATH_STYLE=true` if targeting an on-prem S3/MinIO endpoint.
   - Enter `AWS_ACCESS_KEY_ID` and `AWS_SECRET_ACCESS_KEY` as **encrypted secret values**.
4. Save and restart the content process. Confirm startup logs show `[dataStore:FOUNDER] backend=s3 ...` and prewarming without printing any secrets.

### B. Docker (`.env` File + `entrypoint.sh`)

1. Keep a checked-in `.env.example` with placeholders (`<SHARED_BUCKET>`, `<StudyPrefix>/`) and copy it to a gitignored `.env` with real read-only credentials.
2. In your container `entrypoint.sh`, propagate `FOUNDER_*` and `AWS_*` into `/srv/shiny-server/.Renviron` (Shiny Server strips shell env vars from child R processes unless written to `.Renviron`) and ensure the cache volume (`/cache`) is writable by the `shiny` user.

### C. Local Development & Testing

**Testing against S3 locally** (using read-only keys in a shell session or gitignored `.env`):

```bash
# macOS / Linux
set -a; source .env; set +a
FOUNDER_DATA_BACKEND=s3 \
FOUNDER_CACHE_DIR=/tmp/founder_test_cache \
Rscript -e 'shiny::runApp("deploy/<AppName>", port = 3838)'
```

**Testing against a local staged FST store (`backend=local`)**:

When launching Shiny locally from a repository root, `shiny::runApp("deploy/<AppName>")` temporarily changes R's working directory (`setwd()`) into `deploy/<AppName>/` before sourcing `app.R`. A relative `FOUNDER_DATA_ROOT=staging/<StudyPrefix>` therefore resolves to `deploy/<AppName>/staging/<StudyPrefix>/` and fails with `manifest.csv` not found. Always pass an **absolute path**:

```bash
# macOS / Linux (from the repository root)
FOUNDER_DATA_BACKEND=local \
FOUNDER_DATA_ROOT="$PWD/staging/<StudyPrefix>" \
Rscript -e 'shiny::runApp("deploy/<AppName>", port = 3838)'
```

```powershell
# Windows (PowerShell, from the repository root)
$env:FOUNDER_DATA_BACKEND = "local"
$env:FOUNDER_DATA_ROOT = (Resolve-Path "staging\<StudyPrefix>").Path
Rscript -e 'shiny::runApp("deploy/<AppName>", port = 3838)'
```

Or from an interactive R / RStudio session rooted at the repository (cross-platform):

```r
Sys.setenv(
  FOUNDER_DATA_BACKEND = "local",
  FOUNDER_DATA_ROOT    = normalizePath("staging/<StudyPrefix>")
)
shiny::runApp("deploy/<AppName>", port = 3838)
```

*(Nothing needs to be changed in `app.R` or Posit Connect: `FOUNDER_DATA_ROOT` is ignored when `FOUNDER_DATA_BACKEND=s3`, so this applies only to local-mode smoke tests before syncing to S3.)*

---

## 5. Syncing Data to S3 (CLI Tools & Globus File Manager)

After building a local staged store (e.g., via `foundr::foundr_build_fst_store()` into `staging/<StudyPrefix>/`), sync it to S3 using **AWS CLI**, **`rclone`**, or **Globus File Manager**. When using CLI tools, always run a dry-run preview before executing `--delete`.

### Option 1: AWS CLI (`aws s3 sync`)

Install on macOS (`brew install awscli`) or Windows (`winget install Amazon.AWSCLI`) and configure a named write profile:

```bash
aws configure --profile data-write
# Enter write-capable Access Key ID, Secret Access Key, region (e.g., us-east-1), output: json
```

Preview and execute the sync (omit `--endpoint-url` for standard AWS S3):

```bash
# 1. Preview changes
aws s3 sync staging/<StudyPrefix>/ s3://<SHARED_BUCKET>/<StudyPrefix>/ \
  --profile data-write \
  --endpoint-url https://<S3_ENDPOINT> \
  --delete --dryrun

# 2. Execute sync
aws s3 sync staging/<StudyPrefix>/ s3://<SHARED_BUCKET>/<StudyPrefix>/ \
  --profile data-write \
  --endpoint-url https://<S3_ENDPOINT> \
  --delete
```

### Option 2: `rclone` (Convenient for MinIO / Ceph / On-Prem S3)

Install on macOS (`brew install rclone`) or Windows (`winget install Rclone.Rclone`) and configure an S3 remote (`rclone config`, type `s3`, provider `AWS` or `Minio` / `Ceph`, endpoint `https://<S3_ENDPOINT>`):

```bash
# 1. Preview changes
rclone sync staging/<StudyPrefix>/ <rclone_remote>:<SHARED_BUCKET>/<StudyPrefix>/ --dry-run

# 2. Execute sync
rclone sync staging/<StudyPrefix>/ <rclone_remote>:<SHARED_BUCKET>/<StudyPrefix>/ --progress
```

### Option 3: Globus File Manager (Institutional S3 Collections)

If your institution exposes the S3 bucket as a **Globus** collection, you can transfer the staged store without installing `aws` CLI or `rclone`:

- **Two-pane transfer with Globus Connect Personal *(recommended)*** — preserves the nested `datasets/` directory tree and supports sync/delete options:
  1. **Source pane**: Open your local **Globus Connect Personal** collection and navigate to the repository's `staging/` directory (the parent folder containing `<StudyPrefix>/`).
  2. **Destination pane**: Open the S3 bucket collection at the **bucket root** (`/`). *(Do not navigate into a `<StudyPrefix>/` subfolder first, or you will create nested `<StudyPrefix>/<StudyPrefix>/` paths.)*
  3. Select the `<StudyPrefix>` folder in the source pane.
  4. *(Optional, for re-syncs)* Open **Transfer & Timer Options** and enable **sync — only transfer new or changed files** (checksum or size/modified time) and, when replacing older builds, **delete files on destination that do not exist on source** (equivalent to `--delete`).
  5. Click **Start** to transfer the folder to the bucket.
- **Direct browser upload** *(if not using Globus Connect Personal)*: Create `<StudyPrefix>/` at the bucket root, upload the top-level pinned files (`manifest.csv`, `datasets.rds`, `terms_index.rds`, `timetraits_index.rds`, `help.md`) into it, then upload the `datasets/` subfolders (`datasets/<DatasetName>/*.fst`).
- **Verify after transfer**: Open `<StudyPrefix>/` in the S3 pane and confirm `manifest.csv` and `datasets/` sit directly under `<StudyPrefix>/` (not double-nested).
- **Mapping Globus `Collection` and `Path` to `.env`**:
  - **Globus `Collection`** is only a Globus UI gateway label — it does not go into `.env`.
  - **Globus `Path`**: If your Path starts with the bucket name (`/<bucket-name>/<StudyPrefix>/`), set `FOUNDER_S3_BUCKET=<bucket-name>` and `FOUNDER_S3_PREFIX=<StudyPrefix>/`. If your Collection is already scoped to a single bucket (so Path is `/<StudyPrefix>/` or `/<subpath>/<StudyPrefix>/`), get `FOUNDER_S3_BUCKET` from your S3 console or IT admin and set `FOUNDER_S3_PREFIX` to the Path without a leading `/` (e.g., `<subpath>/<StudyPrefix>/`).

---

## 6. Caching, Prewarming & ETag Freshness

A production S3-backed data layer (as implemented in [dataStore](https://github.com/byandell/dataStore)) should handle four runtime realities cleanly:

- **Per-PID S3 clients**: Memoize `paws.storage::s3()` per process ID (`Sys.getpid()`) so parallel workers (`future::multisession` or forked Shiny processes) never inherit dead curl external pointers.
- **Multi-process disk cache safety**: Guard cache index updates (`.datastore_cache_index.rds`) with `filelock::lock()` and write downloads atomically to `<dest>.part.<pid>` before `file.rename()`.
- **Pinned metadata + LRU eviction**: Pin small boot metadata (`manifest.csv`, lookup indices, `help.md`) so they are exempt from eviction while unpinned data files stay under `FOUNDER_CACHE_MAX_GB`.
- **ETag freshness modes (`FOUNDER_ETAG_CHECK_MODE`)**:
  - `on_stale` *(recommended for production)*: Serves cached files immediately until `FOUNDER_ETAG_CHECK_TTL_SECONDS` (default `600` s) elapses, then runs a lightweight `HeadObject` ETag check and re-downloads only if the S3 object changed.
  - `always` *(recommended for verifying updates)*: Checks ETag on every lookup; re-downloads immediately if changed, skips download if unchanged.
  - `never`: Never re-checks S3 once cached (also skips `cache_touch()` index writes to avoid lock contention under heavy read loads).

---

## 7. Verification & Troubleshooting Runbook

### 1. Test S3 Connectivity from R (`foundr` + `dataStore` Example)

With read-only credentials exported (or sourced from `.env`), verify listing, HEAD metadata, and cached download into a fresh temporary cache:

```bash
FOUNDER_DATA_BACKEND=s3 \
FOUNDER_S3_BUCKET=<SHARED_BUCKET> \
FOUNDER_S3_PREFIX=<StudyPrefix>/ \
FOUNDER_CACHE_DIR=/tmp/founder_s3_smoke_cache \
Rscript -e '
  cfg <- foundr::foundr_config_refresh()
  print(dataStore::s3_list("", cfg = cfg))
  print(dataStore::s3_head("manifest.csv", cfg = cfg))
  p <- foundr::foundr_local_path("manifest.csv")
  cat("Cached manifest:", p, "\n")
  print(utils::read.csv(p))
'
```

### 2. Verify ETag Refresh Behavior

1. Re-run `foundr::foundr_local_path("manifest.csv")` against the warm cache directory with `FOUNDER_ETAG_CHECK_MODE=always` — confirm it validates the ETag cleanly without re-downloading.
2. Make a small non-breaking update (e.g., a whitespace edit in `help.md`), re-sync to S3, and run `FOUNDER_ETAG_CHECK_MODE=always` again — confirm the new ETag triggers a clean refresh.

### 3. Common Issues

| Symptom | Likely Cause | Fix |
| --- | --- | --- |
| `403 Forbidden` / `AccessDenied` | Missing `s3:ListBucket` condition or wrong prefix in IAM policy | Verify `FOUNDER_S3_PREFIX` ends with `/` and matches the IAM policy's `<StudyPrefix>/*` condition. |
| `404` / `NoSuchKey` on `manifest.csv` | Prefix mismatch or files synced into wrong level | Run `dataStore::s3_list("", cfg = foundr::foundr_config())` or `aws s3 ls s3://<SHARED_BUCKET>/<StudyPrefix>/` to verify `manifest.csv` sits directly under `<StudyPrefix>/`. |
| SSL / host resolution error on on-prem S3 | Missing `FOUNDER_S3_ENDPOINT` or virtual-hosted URL mismatch | Set `FOUNDER_S3_ENDPOINT=https://<S3_ENDPOINT>` and `FOUNDER_S3_FORCE_PATH_STYLE=true`. |
| `Data file not found on local backend: staging/.../manifest.csv` | Relative `FOUNDER_DATA_ROOT` passed to `shiny::runApp()` | Pass an absolute path: `FOUNDER_DATA_ROOT="$PWD/staging/<StudyPrefix>"` (or `normalizePath(...)` in R). |
| Cache lock timeout | Crashed process left a stale `.datastore_cache_index.lock` | Clear the cache directory (`rm -rf "$FOUNDER_CACHE_DIR"`) and restart the app. |

---

## Reference Implementation & Further Reading

- [FounderTools](https://byandell-sysgen.github.io/FounderTools/) — Suite architecture, S3/FST storage conventions, Posit Connect / Docker deployment templates, and phased migration guides.
- [dataStore](https://github.com/byandell/dataStore) — Generic R package implementing `datastore_config()`, `local_path()`, per-PID `paws.storage` S3 I/O, `filelock` LRU disk caching, `fst` row-index slicing (`create_fst_rows_index()`, `read_fst_rows()`), and `prewarm_on_boot()`.
- [foundr](https://github.com/byandell-sysgen/foundr) — Founder-specific `foundr_config()`, `foundrStore()`, dual-mode `get_trait_*()` accessors, and `foundr_build_fst_store()` built on top of `dataStore`.
- [Deploy with Posit Connect](README.md)
- [Access Control & Secrets on Posit Connect](access.md)
