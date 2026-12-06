<p align="center">
  <img src="assets/banner.svg" width="100%" alt="Matt Conrad — Software Development Engineer II at AWS. Secure cloud infrastructure, developer tooling, and shipped apps.">
</p>

<p align="center">
  <a href="https://conradmr94.github.io"><img alt="Portfolio" src="https://img.shields.io/badge/Portfolio-conradmr94.github.io-243530?style=for-the-badge&labelColor=111d18&color=243530"></a>
  <a href="https://conradmr94.github.io/resume.pdf"><img alt="Résumé" src="https://img.shields.io/badge/Résumé-PDF-243530?style=for-the-badge&labelColor=111d18&color=243530"></a>
  <a href="https://www.linkedin.com/in/matthew-r-conrad"><img alt="LinkedIn" src="https://img.shields.io/badge/LinkedIn-matthew--r--conrad-243530?style=for-the-badge&labelColor=111d18&color=243530"></a>
  <a href="mailto:matthew.r.conrad1@gmail.com"><img alt="Email" src="https://img.shields.io/badge/Email-say hello-243530?style=for-the-badge&labelColor=111d18&color=243530"></a>
</p>

I design and implement secure, low-latency software across cloud infrastructure, developer
tooling, and consumer products.

**McLean, Virginia** · AWS · Northrop Grumman · U.S. Marine Corps · Georgia Tech MSCS ·
Michigan BSCS · TS/SCI

> Most of the code below is private. Links marked *(private)* go to private repositories and will 404
> unless you have access; ask and I'm happy to walk through any of it.

<p align="center"><img src="assets/divider.svg" width="70%" alt=""></p>

### A year in the woods

<p align="center"><img src="https://raw.githubusercontent.com/conradmr94/conradmr94/output/forest.svg" width="100%" alt="The last year of GitHub contributions drawn as a forest, one tree per day: taller trees on busier days. Redrawn daily."></p>

<p align="center"><img src="assets/divider.svg" width="70%" alt=""></p>

### The trail so far

<p align="center"><img src="assets/trail.svg" width="100%" alt="Career trail: U.S. Marine Corps 2012, University of Michigan 2021, Northrop Grumman 2023, Amazon Web Services now."></p>

<details>
<summary><b>Field notes</b> — roles in detail</summary>

- **Software Development Engineer II, Amazon Web Services** · Nov 2025–present · Herndon, VA —
  how a new service reaches developers: the SDKs, the secure path that delivers them, and the
  release infrastructure behind it.
- **Principal Computer Systems Architect, Northrop Grumman** · May 2023–Oct 2025 ·
  Los Angeles, CA — architecture and reliability of a large, low-latency datacenter
  environment supporting real-time work.
- **Machine Learning Researcher, University of Michigan** · Oct 2021–Oct 2025 · Ann Arbor, MI —
  how people understand, and misunderstand, machine-learning explanations.
- **Counterintelligence Agent · Team Chief · Cyber Network Operator, U.S. Marine Corps** ·
  Aug 2012–Jan 2021

</details>

<p align="center"><img src="assets/divider.svg" width="70%" alt=""></p>

### Selected work

#### [Deva](https://devseccode.com)
`Python` `FastAPI` `OpenGrep` `TypeScript` `Docker` `GCP`

A local-first AI security platform: one scanning engine serving IDE, CLI, CI, extension, and
MCP clients. I architected and built the shared scanning engine, authenticated API,
cross-platform release pipeline, and cloud control plane. Static analysis, dependency review,
compliance mapping, and assisted remediation in one workflow, delivered with integrity checks
and rollback, running on managed, local, or user-provided models.

| Repository | What it is |
| --- | --- |
| [DevSecCode-Core](https://github.com/DevSecCodeInc/DevSecCode-Core) *(private)* | The engine: scanning, compliance mapping, and LLM-assisted finding validation. Every other client is downstream of it. |
| [DevSecCode-EXT](https://github.com/DevSecCodeInc/DevSecCode-EXT) *(private)* | Deva for VS Code, Cursor, Windsurf and other compatible editors; checks code as it changes, including edits made by AI agents. |
| [DevSecCode-CLI](https://github.com/DevSecCodeInc/DevSecCode-CLI) *(private)* | The command-line product, shipped with the signed Core runtime. |
| [DevSecCode-IDE](https://github.com/DevSecCodeInc/DevSecCode-IDE) *(private)* | A security-focused fork of VS Code OSS with scanning, AI remediation and a voice chat assistant built in as workbench contributions. |
| [DevSecCode-NPM](https://github.com/DevSecCodeInc/DevSecCode-NPM) | Public. Gamified local SAST on npm as [`@devseccode/scanner`](https://www.npmjs.com/package/@devseccode/scanner): `npx @devseccode/scanner hunt .` |
| [DevSecCode-VulnerabilityRegistry](https://github.com/DevSecCodeInc/DevSecCode-VulnerabilityRegistry) *(private)* | GCP ingestion service (Cloud Scheduler, Cloud Run, Firestore) that syncs public vulnerability data daily. |
| [DevSecCode-Website](https://github.com/DevSecCodeInc/DevSecCode-Website) *(private)* | Marketing and reference site. |

#### [Zenblis](https://zenblis.com)
`TypeScript` `React` `Firebase` `Stripe` `Google Maps`

A two-sided senior-living marketplace paired with a multi-tenant operating platform for
community teams. I built and launched the marketplace and operator platform: discovery, lead
capture, CRM, email, analytics, listings, subscriptions, scheduling, and role-aware
administration and publishing tools with structured SEO and automated quality coverage.

Code: [Zenblis/Zenblis-Web](https://github.com/Zenblis/Zenblis-Web) *(private)*

#### [Yammoing](https://yammoing.com)
`Swift` `SwiftUI` `TypeScript` `Firebase` `Gemini`

A full-stack iOS health and nutrition platform: barcode, label, and meal-photo analysis with
multimodal AI, HealthKit, subscriptions, and privacy-conscious cloud sync, with resilient data
access across multiple food, venue, and AI services. I architected and shipped the iOS
application and its supporting cloud services.
[App Store](https://apps.apple.com/us/app/yammoing/id6757343455)

Code: [NutriScan](https://github.com/SummerAnn/NutriScan) *(private)* (iOS app and Cloud Functions) ·
[YammoingWeb_netlify](https://github.com/conradmr94/YammoingWeb_netlify) (site)

#### More iOS work
Three more apps, designed, built, and released end to end.

| App | Stack | | |
| --- | --- | --- | --- |
| **motive.** — scheduled motivational prompts with Live Activities, fully on-device | Swift · AlarmKit · WidgetKit | [App Store](https://apps.apple.com/us/app/motive/id6761436873) | [code](https://github.com/conradmr94/motive) *(private)* |
| **BreatheMindful** — guided breathing, focus sessions, sleep tracking, a spatial ambient-sound mixer | Swift · HealthKit · AVFoundation | [App Store](https://apps.apple.com/eg/app/breathemindful/id6757343368) | [code](https://github.com/conradmr94/BreatheWithMe) |
| **Lovocado** — a private, offline-first couples app for plans, memories, messaging and wellness data | Swift · Firebase · HealthKit | [App Store](https://apps.apple.com/us/app/lovocado/id6757644902) | [code](https://github.com/conradmr94/PartnerApp) *(private)* |

<p align="center"><img src="assets/divider.svg" width="70%" alt=""></p>

### Research

**Interpretability Gone Bad: The Role of Bounded Rationality in How Practitioners Understand
Machine Learning.** Harmanpreet Kaur, **Matthew R. Conrad**, et al. *Proc. ACM HCI*, 2024.
[Paper](https://doi.org/10.1145/3637354) · [PDF](https://conradmr94.github.io/Interpretability_Gone_Bad.pdf)

<p align="center"><img src="assets/divider.svg" width="70%" alt=""></p>

### Education & credentials

Georgia Institute of Technology, MS Computer Science (machine learning, in progress) ·
University of Michigan, BS Computer Science, 2024 · CompTIA Security+ and A+, active through
September 2028 · U.S. Marine Corps: Commendation Medal 2020, Achievement Medal 2016 and 2018

<p align="center"><img src="assets/footer.svg" width="100%" alt="A campfire in the woods. Thanks for stopping by the trailhead."></p>
