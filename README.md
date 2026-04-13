# app-shell-template

**Golden-Example-Template** für compleneo-sollevo-Projekte: FastAPI + Next.js 16 +
Postgres + Auth (JWT + TOTP-2FA + Recovery Codes + RBAC) + Docker + Traefik.

Dieses Repo ist ein **GitHub Template Repository**. Du kannst es direkt als
funktionierendes Beispiel lokal laufen lassen — oder als Bootstrap für ein
neues Projekt verwenden (Rebrand auf neuen Namen/Farbe/Credentials).

## Zwei Wege, es zu nutzen

### A) Per Claude-Code-Skill (empfohlen)

```
/init-app-shell mein-projekt
```

Der Skill fragt nach Projektname, Anzeigename, Firma, Logo-Tag, Primärfarbe,
Admin-Credentials und erstellt automatisch:

1. Neues GitHub-Repo unter `compleneo-sollevo/<projekt>` (aus diesem Template)
2. Lokaler Clone
3. String-Substitution aller `appshell` / `AppShell` / `AS` / `#3366cc` /
   `admin@example.com` etc. auf deine Werte
4. Neue Icons (`favicon.ico`, `icon-*.png`, `apple-touch-icon.png`) im
   Projektstil
5. Lockfile-Regeneration (`uv lock`, `pnpm install`)
6. Git commit + push
7. `docker compose up -d --build`
8. Ausgabe der Login-URL

Voraussetzung: installierter `init-app-shell`-Skill in
`~/.claude/skills/init-app-shell/`.

### B) Manuell klonen und rebranden

1. **Template klonen:**
   ```bash
   gh repo create <org>/<projekt> --template compleneo-sollevo/app-shell-template --private
   git clone https://github.com/<org>/<projekt>.git
   cd <projekt>
   ```

2. **Als laufendes Beispiel testen** (ohne Rebrand, mit eingebautem AppShell-Branding):
   ```bash
   cd ~/docker-infra && docker compose up -d      # Traefik starten
   cd <projekt>
   cp .env.example .env
   docker compose up -d --build
   ```

   Nach dem Start:
   - Frontend: <http://appshell.localhost>
   - Swagger: <http://appshell-api.localhost/docs>
   - Health: <http://appshell-api.localhost/health>

3. **Rebranden:** siehe [`docs/templating.md`](./docs/templating.md) für die
   vollständige Liste der zu ersetzenden Strings (~180 Stellen in 40+ Dateien).

## Seed-Zugang im Original-Template

| Feld     | Wert                   |
|----------|------------------------|
| E-Mail   | `admin@example.com`    |
| Passwort | `changeme-please`      |
| Rolle    | `admin`                |

Beim ersten Login wird der 2FA-Flow durchlaufen (QR-Code → TOTP-App →
Recovery-Codes sichern → Dashboard).

**⚠️ Vor Produktivnutzung unbedingt neue Credentials setzen!**

## Tech-Stack

- **Backend:** Python 3.13 + FastAPI (uv-managed), SQLAlchemy async, Alembic
- **Frontend:** Next.js 16 + React 19 + Tailwind CSS v4 + shadcn/ui (pnpm)
- **Datenbank:** PostgreSQL 17
- **Auth:** JWT + TOTP-2FA + Recovery Codes + rollenbasierte Permissions
- **Infrastruktur:** Docker Compose + globaler Traefik (`~/docker-infra`)

## Projektstruktur

```
app-shell-template/
├── backend/           # FastAPI + Alembic + uv
├── frontend/          # Next.js + shadcn/ui
├── docs/              # Dokumentation (auth, rbac, setup, templating)
├── docker-compose.yml
└── .env.example
```

Details siehe [`docs/README.md`](./docs/README.md).
