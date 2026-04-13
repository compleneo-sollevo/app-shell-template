---
name: Template-Roadmap
description: Geplante Verbesserungen am app-shell-template selbst — nicht projekt-spezifisch
type: project
tags: [roadmap, todo, template, appshell]
---

# Template-Roadmap

Dies ist die Roadmap des **Templates selbst** (nicht eines konkreten
Projekts). Für projekt-spezifische TODOs erstelle nach dem Bootstrap eine
neue `roadmap.md`, die diese überschreibt.

## Offen — Template-Verbesserungen

- [ ] Frontend-Dev-Stage im `frontend/Dockerfile` (Hot-Reload via `pnpm dev`
      statt Production-Build)
- [ ] Echtes Audit-Log-Backend (aktuell No-Op-Stub in
      `backend/src/app/services/audit_service.py`)
- [ ] Test-Coverage (pytest für Backend-Auth, playwright/vitest für Frontend)
- [ ] Production-Deployment-Blueprints: Hetzner + Tailscale + Let's Encrypt
- [ ] CI/CD-Workflows (GitHub Actions): Lint, Test, Build, Deploy
- [ ] E-Mail-Versand: Admin-Invite, Password-Reset (SMTP / Resend)
- [ ] Admin-Invite-UI im Frontend (User-Management-Seite)
- [ ] Seed-Migration refactorn: Passwort via Env-Var statt hardcoded

## Nach Bootstrap eines neuen Projekts

Der Skill `init-app-shell` legt eine frische `roadmap.md` im neuen Projekt
an. Diese hier bleibt im Template und listet nur Template-Verbesserungen.
