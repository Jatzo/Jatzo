<img src="header.svg" alt="Jatzo. AI cybersecurity tools, built by Joe. Open to roles in AI security and software development. North East England." width="100%">

I am Joe and Jatzo is the name I build under. I build AI cybersecurity tools and want to do it for a living. Otis and Prompt Gauntlet, the first two projects below, are the best examples. 
Looking for: roles in AI engineering, AI security, AI automation, cybersecurity, LLM evaluation, quality assurance and test automation, or software development, in North East England or remote.  
Contact me: [joe@jatzo.co.uk](mailto:joe@jatzo.co.uk)

## Selected work

**[Otis](https://github.com/Jatzo/Otis-AI-Security-Advisor)**: can a bot answer questions about real vulnerabilities without making things up? It reads NVD, GitHub advisories and CISA KEV, cites its sources, checks every claim against them, and says when it does not know. `Python` `RAG` `AI Security` `LLM Evaluation` `Hallucination Detection`

**[Prompt Gauntlet](https://github.com/Jatzo/Prompt-Gauntlet)**: do published prompt-injection attacks still work on current models? I played 2,331 of them against four targets and none reached the attacker. The positive control got there in only 19 of 400 episodes, so the zero says as much about my setup as about the models. A separate judge process keeps the score. `Python` `Prompt Injection` `LLM Security` `Red Teaming` `Multi-Agent`

**[Fogline](https://github.com/Jatzo/Fogline)**: what do LLM agents do when they can only act through code that checks them? Five civilisations share one map, each run by an LLM ruler that sees only what its own civ has seen. Rulers propose actions as JSON, the engine checks and resolves every one, and every reply is stored, so any run replays exactly. The first full run made 1,404 model calls over 400 ticks. `Python` `LLM Agents` `Agent Guardrails` `Multi-Agent` `Reproducibility`

**[LawTriage](https://github.com/Jatzo/LawTriage-Showcase)**: can a solicitor trust a letter someone wrote with an AI chatbot? LawTriage checks AI-written letters, witness statements and skeleton arguments against the matter file, Find Case Law and legislation.gov.uk, and puts every error beside its source for a solicitor to decide. On 23 test documents it flagged 391 of 403 errors, and gave the exact verdict on 86%, short of my 95% bar. It is still in progress and not yet accurate enough for me to stand behind, so the code stays private until it is. The link is a showcase: what it does, screenshots and results. `Python` `FastAPI` `LLM Evaluation` `AI Assurance` `Document AI` `Legal Tech`

**[3D ThreatMap](https://github.com/Jatzo/3D-ThreatMap)**: what does an attack look like on a globe? Arcs, a live feed and stats over WebSockets. Events are synthetic by default, or a replay of public honeypot data with an ATT&CK-mapped classifier. 173 tests. `Python` `FastAPI` `WebSockets` `MITRE ATT&CK` `Threat Intelligence`

**[Pitwall](https://github.com/Jatzo/Pitwall)**: can a race be simulated the same way every time? A team manager in the browser with a deterministic, calibrated simulation. 352 tests, deployed from CI. `TypeScript` `React` `Simulation` `CI/CD`

## Skills and tools

| Area | What I work with |
| --- | --- |
| AI security | Prompt-injection defence, answers grounded in cited sources, attacker and defender agents tested against a judge, checking model output against evidence |
| LLM engineering | Structured output checked against a schema, the model as a judge of one narrow question, every quote it gives confirmed by code, prompt caching, the batch API, a cost estimate before every call |
| Evaluation | Test sets with hand-checked answer keys, a hold-out set kept apart from tuning, regression and guard sets, a replay harness for prompt changes, an evidence log of every measured change |
| Retrieval | SQLite full-text search ranked by BM25, citations checked against the source. I measured embedding search, found it ranked the right passages worse, and removed it |
| Quality assurance | Tests first, pytest and Hypothesis (property-based tests), Playwright tests in the browser, regression suites, every feature used the way a user would before I call it done. LawTriage has 2,014 tests |
| Detection | Phishing analysis, detection rules, MITRE ATT&CK mapping, email authentication (SPF, DKIM, DMARC), honeypot data |
| Languages | Python, TypeScript, JavaScript, Go, SQL (SQLite), HTML and CSS |
| Frameworks | Flask, FastAPI, React, Vite |
| Platform | Docker, Linux, Git, GitHub Actions, GitHub Pages, REST APIs, WebSockets, OCR (Tesseract), PDF and Word processing, Stripe, Microsoft 365 and Graph |
| Practice | CI on every change, seeded runs that replay exactly, hash-chained audit logs, evidence with every claim, plain-English reports |

## Research

I write about the threats that reach people by email, in plain English. The dangerous emails do not look dangerous.

- [Email spoofing protection across North East businesses](https://jatzo.co.uk/research/north-east-email-spoofing-2026): the public DNS records of 192 businesses, checked on one day
- [ClickFix: getting the victim to run the command](https://jatzo.co.uk/research/clickfix)
- [Device code phishing: the sign-in page is real](https://jatzo.co.uk/research/device-code-phishing)
- [Detection rules mapped to MITRE ATT&CK](https://jatzo.co.uk/research/mitre-attack-mapping): how each rule maps, and why some map to nothing

## Jatzo

[Jatzo](https://jatzo.co.uk) catches phishing and invoice fraud, then explains what it found in plain English. It has 172 detection rules and 5 free checks a month: [try one](https://jatzo.co.uk/free-check). Agencies can also hire me for [white-label development](https://jatzo.co.uk/white-label-developer).

## Outside work

OSRS, mostly. I built [Maxed-Out](https://github.com/Jatzo/Maxed-Out), a tower defence in the browser where a genetic algorithm learns where to build, and you can watch it. It is an unofficial fan project and is not affiliated with Jagex.

## Background

I got my first laptop at 9. Security and development stayed a hobby for years, until voluntary redundancy at the end of 2025 let me do it properly. This account is new. The interest is not.
