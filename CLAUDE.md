# AppShell — AI Instructions

## Projekt-Kontext

Dies ist das **Golden-Example-Template** `compleneo-sollevo/app-shell-template`:
eine generische, direkt lauffähige App-Shell (FastAPI + Next.js + Postgres +
Auth + Docker + Traefik), die als Startpunkt für neue Projekte dient.

Wenn du diese Datei in einem **bereits rebrandeten Projekt** liest (nicht
mehr `AppShell`), wurde das Template via Skill `init-app-shell` oder manuell
substituiert. In beiden Fällen ist der Stack identisch — nur die Strings
(Namen, Farben, Hostnames, Seed-Credentials) sind projekt-spezifisch.

## Tech-Stack

- **Backend**: FastAPI (Python 3.13), SQLAlchemy async, Alembic, Pydantic v2,
  uv als Package-Manager. Code unter `backend/src/app/`.
- **Frontend**: Next.js 16 (App Router), React 19, Tailwind v4, shadcn/ui,
  Zustand (nur auth-store), TanStack Query, pnpm. Code unter `frontend/src/`.
- **DB**: Postgres 17.
- **Reverse-Proxy**: Globaler Traefik aus `~/docker-infra/`. Hosts:
  `appshell.localhost` (Frontend), `appshell-api.localhost` (Backend) —
  nach Rebrand entsprechend `{slug}.localhost` / `{slug}-api.localhost`.

## Konventionen

- **Neues Next.js**: Siehe `frontend/AGENTS.md` — vor Next.js-Code bitte in
  `node_modules/next/dist/docs/` den relevanten Guide lesen. APIs und File-
  Conventions können von Training-Daten abweichen.
- **Dokumentation**: Jede nicht-triviale Änderung wird parallel in `docs/`
  festgehalten (Struktur siehe `docs/README.md`). Markdown mit Frontmatter.
- **Migrations**: Alembic in `backend/src/app/db/migrations/versions/`.
  Beim Anlegen neuer Migrations Revision-IDs nummerisch fortführen
  (`003_...`, `004_...`).
- **Branding**: Primärfarbe als `--primary` in `frontend/src/app/globals.css`
  (OKLch) und als `theme_color` in `frontend/src/app/manifest.ts` (hex).
  Icons im `frontend/public/`-Ordner.

## Seed-Admin

- E-Mail: `admin@example.com`
- Passwort: `changeme-please`
- Rolle `admin`, status `active`, `totp_enabled=false` → erster Login
  triggert 2FA-Setup.

**⚠️ Vor Produktiv-Einsatz unbedingt ändern!** In einer fresh-bootstrapped
Version (durch den Skill) sind diese Werte bereits durch deine Eingaben
ersetzt.

## Lokale Dev-Kommandos

```bash
# Alles via Docker (empfohlen)
docker compose up -d --build
docker compose logs -f backend
docker compose exec backend alembic upgrade head   # falls manuell nötig

# Backend direkt (ohne Docker)
cd backend
uv sync
uv run uvicorn app.main:app --reload

# Frontend direkt (ohne Docker)
cd frontend
pnpm install
pnpm dev
```

## Auth-Flow in Kürze

1. `POST /api/v1/auth/login` mit `{email, password}` → liefert `temp_token`.
2. Wenn `totp_enabled=false`: `POST /api/v1/auth/mfa/setup` mit `temp_token`
   → QR + secret. User scannt, sendet Code an `POST /api/v1/auth/mfa/enable`
   → Recovery-Codes + `access_token`.
3. Wenn `totp_enabled=true`: `POST /api/v1/auth/login/verify-2fa` mit
   `temp_token` + TOTP/Recovery-Code → `access_token`.
4. `access_token` im localStorage (`access_token`), wird vom `ApiClient` in
   `frontend/src/lib/api-client.ts` automatisch als Bearer-Header gesetzt.
5. 401-Response löst Redirect auf `/login` aus.

## Rebrand-Referenz

Die vollständige Liste der zu substituierenden Strings steht in
[`docs/templating.md`](./docs/templating.md). Der Skill `init-app-shell`
macht das automatisch, kann aber auch manuell angewendet werden.

## Non-Goals (im Template-Zustand)

- Fachfeatures (Dashboards, Reports, Workflows) — kommen pro Projekt
- Echtes Produktions-Deployment (kein CI/CD, keine Let's Encrypt)
- E-Mail-Versand / Admin-Invite-UI
- Umfangreiches Test-Coverage
