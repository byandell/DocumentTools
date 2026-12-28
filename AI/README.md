---
title: "AI (Artificial Intelligence)"
parent: "Document Tools"
nav_order: 6
has_children: true
permalink: /AI/
---

# AI (Artificial Intelligence)

This is a growing collection of references and material about AI, concepts, tools and environments.
To learn about (generative) AI, start with the self-paced workshop on
[Generative AI & Prompt Engineering (Tyson Swetnam)](https://tyson-swetnam.github.io/intro-gpt/).

- [View AI Slides](https://byandell.github.io/DocumentTools/quarto/AI.html)
- [Articles about AI](#articles-about-ai)
  - [How might we think about AI?](#how-might-we-think-about-ai)
  - [What about ethics and environmental impact of AI?](#what-about-ethics-and-environmental-impact-of-ai)
  - [AI and Scientific Community](#ai-and-scientific-community)
- Additional Pages
  - [AI Tools & IDEs](tools/README.md)
    - [VS Code–Family AI IDEs](tools/IDE.md)
    - [Modify Editor AI Behavior](tools/editor.md)
    - [Connect Box Drive to AI Workspaces](tools/box.md)
    - [What is an AI Harness?](tools/harness.md)
    - [Research & NSF AI Platforms](tools/platforms.md)
    - [Team Science Platforms](tools/team.md)
  - [AI Models](models/README.md)
    - [Google Gemini & Antigravity](models/gemini.md)
  - [Craft Prompts](prompts/)
    - [Prompt Overview & Style Guide](prompts/overview.md)
    - [Triage Prompts to Skills](prompts/triage.md)
    - [Engineer Prompts](prompts/engineer.md)
  - [Engineer Context](context/README.md)
    - [Agents and Workspace Rules](context/agents.md)
  - [Create and Use AI Skills](skills/README.md)
    - [DocumentTools Companion Skills](skills/companion.md)
    - [Plan DocumentSuite Metarepo](skills/documentskills.md)
    - [Stage Prompt-to-Skills Lifecycle](skills/lifecycle.md)
    - [Skills Autonomy & Portability Workflow](skills/autonomy.md)
    - [Explore Skills Ecosystem](skills/ecosystem.md)

## Articles about AI

Interestingly, when I started populating this list, AI hallucinated several entries, which I had to go back and properly curate.

### How might we think about AI?

As Ezra Klein noted
[recently](https://www.nytimes.com/2026/03/29/opinion/ai-claude-chatgpt-gemini-mcluhan.html) ⚠️, John Culkin (1967) provided a helpful summary of Marshall McLuhan's ideas:

- “We shape our tools and thereafter they shape us.”
- “The environments set up by different media are not just containers for people; they are processes which shape people.”

Klein went on 'to steal one more McLuhanism, “the numb stance of the technological idiot” [is] to treat A.I. as merely a tool waiting passively for our use. To use A.I. deeply is to engage in a process, not just to push a button. It will reshape us; it already is. We have to be attentive to how.'

Jaron Lanier has written and spoken extensively about AI.
His provocative
[There is no AI](https://byandell.github.io/Jaron-Lanier-There-is-no-AI/)
reframed AI as a tool for human social collaboration,
particularly when credit for sources encourages data dignity.

A couple articles point out that new startups have found
early success in building new tools with AI agents
while legacy companies (think Google)
see only marginal replacement of human force by AI agents.
AI's disruption of the workforce is real, and it may be radically changing
what we do.
However, rather than eliminating the need for people,
many (most?) realms of society and industry have an opportunity to rethink
how we work and collaborate.
As multiple authors writing in early 2026 point out,
this is not a future event, but something we are now experincing.

- [There is no AI](https://byandell.github.io/Jaron-Lanier-There-is-no-AI/)
- [An Inconvenient Truth About AI (Rutger Bregman, Substack)](https://rutgerbregman.substack.com/p/an-inconvenient-truth-about-ai)
- The Atlantic on AI (2026)
  - [The AI-Panic Cycle—And What’s Actually Different Now (Charlie Warzel)](https://www.theatlantic.com/podcasts/2026/02/the-ai-panic-cycle-and-whats-actually-different-now/686077/)
  - [What Do the People Building AI Believe? (Charlie Warzel)](https://www.theatlantic.com/podcasts/2026/02/what-do-the-people-building-ai-believe/686173/)
  - [America Isn’t Ready for What AI Will Do to Jobs (Josh Tyrangiel)](https://www.theatlantic.com/magazine/2026/03/ai-economy-labor-market-transformation/685731/)
  - [Don’t Call It ‘Intelligence’ (Charles Yu)](https://www.theatlantic.com/ideas/2026/03/intelligence-concept/686121/)
- New York Times on AI (2026)
  - [I Saw Something New in San Francisco (Ezra Klein)](https://www.nytimes.com/2026/03/29/opinion/ai-claude-chatgpt-gemini-mcluhan.html) ⚠️
  - [Coding After Coders: The End of Computer Programming as We Know It (Clive Thompson)](https://www.nytimes.com/2026/03/12/magazine/ai-coding-programming-jobs-claude-chatgpt.html) ⚠️
  - [The Workers Letting AI Do Their Jobs (The Daily)](https://www.nytimes.com/2026/04/14/podcasts/the-daily/ai-coders.html) ⚠️
  - [The Small-Business Owners Managing Whole Armies of A.I. Employees (Clive Thompson)](https://www.nytimes.com/2026/06/04/magazine/ai-agents-openclaw-small-business.html) ⚠️
  - [The World’s Leading Deepfake Expert No Longer Trusts His Own Eyes (Hany Farid)](https://www.nytimes.com/2026/06/14/us/ai-deepfake-hany-farid.html) ⚠️
- [What is the Future of AI? (Forbes)](https://www.forbes.com/sites/gilpress/2026/02/16/what-is-the-future-of-ai-heres-what-one-successful-investor-says/?ctpv=searchpage)

### What about ethics and environmental impact of AI?

AI companies are under pressure from the public and the
scientific community to address security concerns and to
dramatically reduce their environmental impact.
The power, land and water demands of more data centers
for AI companies appear to be environmentally unsustainable
while the risks from AI-assisted sabatoge
of public infrastructure grows.

Recent insights (see Buhler et al. cited below)
argue that the future of AI for science research
does not need massive data centers and commercial AI
but rather personal computing and local open-weight AI models.
Emerging thinking argues to require AI development
to support communities impacted by data center development
through transforming the workforce and protecting and nourishing
precious water and land upon which they live.

Below is an eclectic collection of resources about AI and its implications.
See for instance my recent blogs that
touch on these topics.

- Yandell Blogs
  - [An Eye for an AI](https://byandell.github.io/An-Eye-for-an-AI/)
  - [The Pope and AI](https://byandell.github.io/The-Pope-and-AI/)
  - [AI Goes Rogue](https://byandell.github.io/AI-Goes-Rogue/)
- Buhler CK, Pérez F, Boettiger C (2026)
Why scientists should lead the shift away from AI mega data centres.
*Nature 656*: 296-298.
[DOI:10.1038/d41586-026-02451-2](https://doi.org/10.1038/d41586-026-02451-2)
- [What does AI cost? (CU ESIIL)](https://cu-esiil.github.io/Project_group_OASIS/ai-for-sustainability/what-does-it-cost/)
- [On AI, Sustainability, and the Tensions Worth Keeping (Juan Maestre)](https://setx-uifl.org/esiil-2026/)
- [Ethics of AI (Tyson Swetnam Blog)](https://tysonswetnam.com/blog/posts/2025-01-14-gpt101/#ethics-of-ai)
- [The uncritical adoption of AI in science is alarming — we urgently need guard rails (Nature)](https://www.nature.com/articles/d41586-026-01557-x)
- [AI and Data Sovereignty Conference (Seed for Change, 10 Oct 2026)](https://www.seedsforchange.se/groundwork#comp-mp13qhl75)
- [No Data Centers on Native Land Campaign (Honor Earth)](https://Honorearth.org/stopdatacolonialism)
- [Data Center AI Populism (NYT Opinion)](https://www.nytimes.com/2026/08/31/opinion/data-centers-ai-populism.html)

### AI and Scientific Community

These references were gleaned from the [ESIIL Network Slack Channel](https://esiil.slack.com/archives/C03KLSEEYF8).

- [ESIIL AI for Sustainability Summit 2026 (Juan Maestre, LinkedIn)](https://www.linkedin.com/posts/juanpedromaestre_esiil-2026-share-7463707566229991425-mPDk)
- [Algorithmic Monocultures in Hiring (arXiv)](https://arxiv.org/abs/2605.27371)
- [The Machine Consumes Itself: Artificial Intelligence and the End of Publish-or-Perish (Postdigital Science & Education)](https://doi.org/10.1007/s42438-026-00666-0)
- [Ecology is not yet ready for AI—and why that matters (PNAS)](https://doi.org/10.1073/pnas.2533976123) ⚠️
- [Legacies of foundation species shape life after death (Science Advances)](https://doi.org/10.1126/sciadv.aef9983) ⚠️
- [The governance gap threatening long-term ecological archives (EOS)](https://eos.org/opinions/the-governance-gap-threatening-long-term-ecological-archives/)
- [Researchers who use hallucinated references to face arXiv ban (Nature)](https://www.nature.com/articles/d41586-026-01595-5)
- [Leveraging Al for Greenhouse Gas Monitoring and Accountability: Webinar Series
Ensuring Data Quality, Access, and Trust in GH Emissions Information
(National Academies)](https://www.nationalacademies.org/projects/DEPS-BEES-25-P-692/events/archive)
- [Operational Tropical Cyclone Forecasting with AI (Nature, 2026)](https://doi.org/10.1038/s41586-026-10953-2)
- AI Challenges Math
  - [Jacob T Simerman Math wins Fields Medal and joins OpenAI (The Atlantic, 2026)](https://www.theatlantic.com/technology/2026/07/jacob-tsimerman-math-fields-medal-openai/688120)
  - [Leiden declaration warns AI is challenging the core values of mathematics (Universiteit Leiden)](https://www.universiteitleiden.nl/en/news/2026/06/leiden-declaration-warns-ai-is-challenging-the-core-values-of-mathematics)
  - [I wish we had more time to do this slowly (New Scientist)](https://www.sciencedirect.com/science/article/abs/pii/S0262407926012741)
  - [Why mathematician Terence Tao thinks AI must spark a rapid revolution (New Scientist)](https://www.newscientist.com/article/2583307-why-mathematician-terence-tao-thinks-ai-must-spark-a-rapid-revolution/)

#### Energy and Water Reports

- [The Environmental Cost of Artificial Intelligence: Carbon, Water, and Land Footprints (UN University)](https://unu.edu/inweh/collection/environmental-cost-of-AIs-Enrgy-Use-Carbon-water-and-land-footprints)
  - [AI’s environmental costs threaten water, land and climate (UN)](https://news.un.org/en/story/2026/06/1167658)
  - [Rising Emissions, Depleting Water and Vanishing Land—UN Scientists: AI Is Threatening Natural Resources for Billions (UN University)](https://unu.edu/inweh/news/environmental-cost-of-AIs-Enrgy-use-carbon-water-and-land-footprints)
  - [New Form of Imperialism": Renowned U.N. Scientist on AI Boom's Huge Water, Carbon & Land Footprint (DemocracyNow!)](https://www.democracynow.org/2026/6/12/ai_data_centers_water_waste)
- [Data centers are growing in Texas, but big questions remain about water use (UT News)](https://news.utexas.edu/2026/05/06/data-centers-are-growing-in-texas-but-big-questions-remain-about-water-use/)
  - [Water Requirements for Data Centers (UT Bureau of Economic Geology)](https://compass.beg.utexas.edu/assets/publications/Water_Requirements_for_DC_White_Paper.pdf) (missing)
  - [Thirsty Data: Water Use and the Projected Data Center Boom in Texas (HARC)](https://harcresearch.org/wp-content/uploads/2026/01/Thirsty-Data-Water-Use-and-The-Projected-Data-Center-Boom-in-Texas.pdf)
- [United States Data Center Energy Usage Report (LBNL)](https://eta-publications.lbl.gov/sites/default/files/2024-12/lbnl-2024-united-states-data-center-energy-usage-report.pdf)
- [Data Center Infrastructure in the United States, March 2026 (Nat Lib Rockies)](https://docs.nlr.gov/docs/gen/fy26/99908.jpg)
- [Data Center Map](https://www.datacentermap.com/)

#### Company Statements

- [Sustainable by Design (Microsoft)](https://www.microsoft.com/en-us/microsoft-cloud/blog/2024/12/09/sustainable-by-design-next-generation-datacenters-consume-zero-water-for-cooling/)
- [Commitment to Climate Conscious Data Center Cooling (Google)](https://blog.google/company-news/outreach-and-initiatives/sustainability/our-commitment-to-climate-conscious-data-center-cooling/)
- [AI Energy Innovation Climate Research (NVIDIA)](https://blogs.nvidia.com/blog/ai-energy-innovation-climate-research/)

#### Carbon-neutral and micro data center forecasts and best practices

- [Carbon Neutral Data Centers Market Forecasts (GII Research)](https://www.giiresearch.com/report/smrc2007748-carbon-neutral-data-centers-market-forecasts.html)
- [Carbon Neutral Data Center 2030 (Computer Forecast)](https://www.computeforecast.com/blogs/carbon-neutral-data-center-2030/)
- [ScienceDirect](https://www.sciencedirect.com/science/article/pii/S2589004225019662) ⚠️
- [Zero Edge Cloud Data Sovereignty (Salish Tribal Alliance)](https://salishtribalalliancegroup.com/data-centers) ⚠️
- [Modern data center sustainability best practices to consider (TechTarget)](https://www.techtarget.com/searchDataCenter/tip/Modern-data-center-sustainability-best-practices-to-consider)
- [Micro Data Centers: The Future of Edge Computing (GBC Engineers)](https://gbc-engineers.com/news/micro-data-centers)
- [Micro Data Centers: A Practical Guide for Small IT Teams (Data Center Knowledge)](https://www.datacenterknowledge.com/modular-data-centers/micro-data-centers-a-practical-guide-for-small-it-teams)
