---
domain: engineering-culture
subdomain: small-team-infrastructure
concept: bare-metal-cloud-small-team
title: Building a Bare-Metal Cloud Provider with 48 People: Railway
sources:
  - title: "Building a bare-metal cloud provider with 48 people: Railway"
    url: "https://newsletter.pragmaticengineer.com/p/building-a-bare-metal-cloud-provider"
    author: "Gergely Orosz"
    date: "2026-12-09"
---

# Building a Bare-Metal Cloud Provider with 48 People: Railway

Jake Cooper, founder and CEO of Railway, describes how a startup of fewer than 50 people built its own bare-metal data centers. Railway began in 2020 as a tool to provision Postgres over a REST API, born from Jake's frustration with the AWS dashboard, and grew to over 5 million users. The company designs its own racks with double or triple redundancy across networking, CPU, power, and storage, letting it run data centers without onsite engineers; Jake once pulled a cable from a production machine to prove the redundancy worked (Orosz, 2026).

The move to bare metal defied conventional wisdom that building your own data center is uneconomical. Jake ran the numbers and found each server would pay back in about 2.5 months rather than the commonly cited four years, though the payback period has lengthened as hardware prices rose. A series of bad GCP outages prompted the shift, and Railway still rents cloud capacity when demand outpaces purchasable hardware. The company is also feeling the CPU crunch: prices can jump 20-30% between quote and order confirmation (Orosz, 2026).

AI agents now drive 70% of Railway's users, up from 5% in January, a shift aided by the company's Stack Overflow-style support forum, Central Station, whose engineer-written answers form a large knowledge base that agents have been trained on. Railway invests heavily in formal testing, using Stateright, TLA+, and Antithesis, and built a custom distributed filesystem in Rust with the help of AI agents and formal verification. Jake says if he started today he would choose Rust, and expects to remove Go from the stack next year (Orosz, 2026).

On people and process, Railway runs a six-week onboarding and engineers rarely work weekends; Jake rejects the 996 model as leaving no energy for creativity. After an October security breach, the team adopted a "fight fire with fire" approach of continuously attacking its own codebase with abliterated models and favoring broad public disclosure. Jake expects system lifespans at AI hypergrowth companies to shrink from 18 months to 6-9 months, and values taste, structure, and agency in standout engineers (Orosz, 2026).

- Railway runs bare-metal data centers with under 50 people by designing fully redundant racks, achieving a server payback period of roughly 2.5 months instead of the commonly cited four years.
- AI agents make up 70% of Railway's users, up from 5% in January, helped by the Central Station support forum's engineer-written knowledge base.
- The team uses Stateright, TLA+, and Antithesis for formal verification and built a custom distributed filesystem in Rust with AI agents; Jake would pick Rust if starting over.
- After an October security breach, Railway adopted continuous self-hacking with abliterated models and broad public disclosure.
- Jake values taste, structure, and agency in engineers, runs a six-week onboarding, and rejects the 996 work model.