# Smart Employee Management System — PS21

**Track:** PS21 — Microservices & Distributed Systems  
**Build:** Build with GraftCode Hackathon

A small employee management demo organized into independent User and Attendance services, with a browser dashboard.

## Architecture

- **User Service:** register/list employees and look up employee details.
- **Attendance Service:** mark attendance and view attendance records.
- **Frontend:** static HTML/CSS/JavaScript dashboard.
- **GraftCode:** intended service-to-service and frontend-to-backend integration using generated Grafts and Gateway.

> Important: This repository contains the runnable local demo. The GraftCode generated package and Gateway connection must be created from your own GraftCode Portal/Vision output. Do not claim remote Graft calls are working until you have installed the generated package, configured the actual Gateway endpoint, and tested the calls.

## Run locally

Requires Python 3.10+.

```bash
python -m venv .venv
# Windows:
.venv\\Scripts\\activate
# macOS/Linux:
source .venv/bin/activate

pip install -r requirements.txt
python app.py
```

Open http://127.0.0.1:8000

## GraftCode integration checklist (PS21)

1. Create a project in the GraftCode Portal and generate a Project Key.
2. Keep the key in `.env` (never commit it).
3. Host the User and Attendance receiver modules with GraftCode Gateway (`gg`).
4. In GraftCode Vision, generate the caller Graft package for the selected runtime.
5. Copy the exact package install command, imports, method names and `GraftConfig` shape from Vision. These values are generated and must not be guessed.
6. Install the generated Grafts in the caller(s), configure the actual Gateway WebSocket host before the first call, and replace the local demo calls with generated Graft method calls.
7. Test FE-BE and BE-BE calls end-to-end and update this README with the actual package names, commands, endpoint and screenshots.

Official documentation:
- https://docs.graftcode.com/quick-start
- https://docs.graftcode.com/introduction/how-graftcode-works
- https://docs.graftcode.com/how-to-guides/obtain-and-install-a-graft
- https://docs.graftcode.com/operations/environment-and-configuration

## Security

- `.env` is ignored by Git.
- Never commit Project Keys, passwords, or personal data.
- This is a hackathon demonstration; add authentication, authorization, persistent storage and production hardening before real deployment.

## Current demo scope

The local demo uses in-process Python service classes behind a small web app so that the user flows can be tested immediately. This local mode is not proof of GraftCode remote execution. Complete the checklist above to satisfy the GraftCode integration requirement.
