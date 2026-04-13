---
name: Template-Substitution
description: Vollständige Liste der zu ersetzenden Strings beim Rebrand von app-shell-template auf ein neues Projekt
type: reference
tags: [template, substitution, rebrand, bootstrap, appshell]
related: [../README.md, architecture.md]
---

# Rebrand-Anleitung

Dieses Template verwendet **Golden-Example-Strings** (`appshell`, `AppShell`,
`AS`, `#3366cc`, `admin@example.com`, `changeme-please`) als reale,
funktionierende Werte. Das Template ist direkt lauffähig — und durch
deterministisches String-Replacement kannst du es auf ein neues Projekt
umstellen.

Wenn du den **Skill `init-app-shell`** nutzt, macht er das automatisch. Dieser
Guide beschreibt die manuelle Variante (oder dient als Referenz zum
Debuggen des Skills).

## Variablen

| Variable | Template-Wert | Dein Projekt (Beispiel ethicLine) |
|---|---|---|
| `{slug}` | `appshell` | `ethicline` |
| `{name}` | `AppShell` | `ethicLine` |
| `{company}` | `AppShell GmbH` | `ethicLine GmbH` |
| `{tag}` | `AS` | `EL` |
| `{color}` | `#3366cc` | `#151515` |
| `{color_oklch}` | `oklch(0.5 0.18 265)` | `oklch(0.17 0 0)` |
| `{admin_email}` | `admin@example.com` | `marcel.bosse@compleneo.de` |
| `{admin_password}` | `changeme-please` | (eigene wählen) |
| `{admin_name}` | `Admin User` | `Marcel Bosse` |
| `{postgres_port}` | `5432` | (freier Port wählen) |

`{slug}` muss lowercase, dns-sicher sein (nur `a-z`, `0-9`, `-`), weil er in
Hostnames und Container-Namen landet.

## Globale String-Ersetzung (Reihenfolge beachten!)

Längere Strings **zuerst**, damit `appshell-postgres` nicht schon durch
`{slug}` zerstückelt wird.

```
1.  "AppShell GmbH"                       → "{company}"
2.  "appshell-api.localhost"              → "{slug}-api.localhost"
3.  "appshell-postgres"                   → "{slug}-postgres"
4.  "appshell-backend"                    → "{slug}-backend"
5.  "appshell-frontend"                   → "{slug}-frontend"
6.  "appshell.localhost"                  → "{slug}.localhost"
7.  "appshell_user"                       → "{slug}_user"
8.  "appshell_dev_password"               → "{slug}_dev_password"
9.  "appshell-sidebar-sections"           → "{slug}-sidebar-sections"
10. "appshell-recovery-codes"             → "{slug}-recovery-codes"
11. "AppShell"                            → "{name}"
12. "appshell"                            → "{slug}"
13. "name@example.com"                    → "name@{email_domain}"
14. "admin@example.com"                   → "{admin_email}"
15. "Admin User"                          → "{admin_name}"
16. "#3366cc"                             → "{color}"
```

## Datei-spezifische Ersetzungen

### `frontend/src/app/globals.css`

Ersetze **nur diese vier CSS-Custom-Properties** (nicht `--foreground`,
`--background`, usw. — die bleiben schwarz/weiß):

```css
--primary:         oklch(0.5 0.18 265);    →  oklch(...)  # {color_oklch}
--ring:            oklch(0.5 0.18 265);    →  oklch(...)
--sidebar-primary: oklch(0.5 0.18 265);    →  oklch(...)
--sidebar-ring:    oklch(0.5 0.18 265);    →  oklch(...)
--chart-1:         oklch(0.5 0.18 265);    →  oklch(...)
```

Zum Konvertieren von Hex zu OKLch kannst du z.B.
<https://oklch.com> benutzen oder eine Python-Lib wie `coloraide`.

### Logo-Tag (`AS` → `{tag}`) in spezifischen Files

Wird **nicht** global ersetzt, weil `AS` zu kurz ist und z.B. in SQL-`AS`
oder Python-`as` kollidieren könnte. Scope:

| Datei | Alt | Neu |
|---|---|---|
| `frontend/src/app/apple-icon.tsx` | `EL` / `AS` im Text-Element | `{tag}` |
| `frontend/src/app/opengraph-image.tsx` | `AS` im `<span>` | `{tag}` |
| `frontend/public/icon.svg` | `>AS</text>` | `>{tag}</text>` |
| `frontend/src/components/layout/app-sidebar.tsx` | `AS` im Logo-Div | `{tag}` |
| `frontend/src/app/(auth)/login/page.tsx` | `AS` im Logo-Div | `{tag}` |
| `frontend/src/app/(auth)/register/page.tsx` | `AS` im Logo-Div | `{tag}` |

### Seed-Passwort

`backend/src/app/db/migrations/versions/002_seed_rbac.py`:

```python
hashed = bcrypt.hashpw(b"changeme-please", bcrypt.gensalt()).decode("utf-8")
```

Ersetze `changeme-please` durch dein Klartext-Passwort (das bcrypt-Hashing
passiert zur Migrations-Laufzeit).

## Binary Icons regenerieren

Die PNG/ICO-Dateien im `frontend/public/`- und `frontend/src/app/`-Ordner
enthalten `AS` auf blau (`#3366cc`). Nach Rebrand müssen sie neu gerendert
werden:

- `frontend/public/favicon.ico`
- `frontend/public/icon-192x192.png`
- `frontend/public/icon-512x512.png`
- `frontend/public/apple-touch-icon.png`
- `frontend/src/app/favicon.ico`
- `frontend/public/icon.svg` (Text-basiert, wird bei String-Replace
  automatisch mitgenommen)

Einfachster Weg (macOS): Chrome-Headless rendert HTML-Templates mit neuer
Farbe + Tag, `sips` konvertiert PNG → ICO. Siehe `init-app-shell`-Skill
(`render-icons.sh`) für ein Fertig-Script.

## Lockfiles regenerieren

Nach Änderung von `backend/pyproject.toml` und `frontend/package.json`:

```bash
cd backend  && uv lock
cd frontend && pnpm install
```

## Verifikation nach Rebrand

```bash
# Keine 'appshell' / 'AppShell' Strings mehr?
grep -rIn "appshell\|AppShell" . --include='*.py' --include='*.ts' --include='*.tsx' \
  --include='*.yml' --include='*.md' --include='*.json' --include='*.css' \
  --include='*.svg' --include='.env*'
# Erwartet: nur noch in Kommentaren/Lockfiles, die harmlos sind.

# Docker-Stack läuft?
cp .env.example .env
docker compose up -d --build
curl http://<slug>-api.localhost/health
# Erwartet: {"status":"ok","version":"0.1.0"}
```
