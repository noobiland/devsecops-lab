# devsecops-lab
 
> DevSecOps transition lab — security tooling, CI/CD hardening, and AppSec practice built on a QA/automation foundation.
 
---
 
## About
 
I'm a QA/automation engineer (Playwright, Python, CI/CD) transitioning into DevSecOps and AppSec.
This repo documents that journey — hands-on labs, security tooling integration, and pipeline hardening
exercises built incrementally across four phases.
 
The focus is on shifting security left: SAST, DAST, SCA, secrets management, container hardening,
and threat modeling integrated into real pipelines — not standalone exercises.
 
---
 
## Roadmap
 
| Phase | Focus | Status |
|---|---|---|
| 1 — Fundamentals | PortSwigger labs, OWASP Top 10, Python scripting, STRIDE | 🟢 active |
| 2 — Portfolio build | Secure CI/CD pipeline project, Docker hardening, Snyk/SAST integration | ⬜ upcoming |
| 3 — Interview prep | Threat models, Python security scripts, behavioral stories | ⬜ upcoming |
| 4 — Job search | Apply mid-tier → top targets (Snyk, GitHub, Cloudflare et al.) | ⬜ upcoming |
 
---
 
## Structure
 
```
devsecops-lab/
├── README.md
├── scripts/              # Python security tooling practice
│   └── url_checker.py
├── notes/                # Vulnerability research — defender perspective
│   ├── sqli.md
│   └── xss.md
├── pipeline/             # CI/CD with security gates (Phase 2)
├── container-security/   # Docker hardening exercises (Phase 2)
└── threat-models/        # STRIDE docs tied to pipeline project (Phase 2–3)
```
 
---
 
## Current work — Phase 1
 
- **PortSwigger Web Security Academy** — working through server-side topics. Notes in `notes/` focus on detection and prevention, not just exploitation mechanics.
- **Python scripting** — rebuilding hands-on fluency without AI assistance. Starting with a URL HTTP response checker; scripts in `scripts/`.
---
 
## Background
 
Current role: Lead QA/automation engineer with hands-on experience embedding Semgrep (SAST), OWASP ZAP (DAST),
and Snyk (SCA) into CI/CD pipelines; writing adversarial test cases against the OWASP Top 10;
and applying STRIDE threat modeling in design reviews.
 
Target roles: senior DevSecOps / AppSec engineer
