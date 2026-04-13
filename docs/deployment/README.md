---
name: Deployment (Platzhalter)
description: Platzhalter für Prod-Deployment — wird pro Projekt nach dem Template-Bootstrap befüllt
type: reference
tags: [deployment, production, todo, appshell]
---

# Deployment

> ⚠️ **Noch nicht befüllt.** Das Template zielt auf lokales Dev-Setup ab.
> Produktions-Deployment wird pro Projekt individuell geplant.

## Typische Fragen pro Projekt

- **Hosting:** VPS (Hetzner, Scaleway), Managed (Fly.io, Railway), oder
  Self-hosted auf vorhandener Infrastruktur?
- **Domain + TLS:** Eigene Domain oder Subdomain? Let's Encrypt
  automatisiert oder manuell?
- **CI/CD:** GitHub Actions, GitLab CI, oder direkt `docker compose pull`
  auf dem Server?
- **Secrets:** `.env.production` per SCP, Secret-Manager (Vault, Doppler),
  oder Environment-Variablen direkt im Hoster?
- **Backups:** `pg_dump`-Cron + Offsite-Storage, oder Managed Postgres?
- **Monitoring:** Uptime Kuma, Grafana + Prometheus, oder
  Managed (Datadog, Honeybadger)?

## Referenz-Setup (compleneo-sollevo Stil)

Für compleneo-sollevo-Projekte hat sich bewährt:

- Hetzner CX33 + Docker + Tailscale-only SSH + UFW + fail2ban
- Traefik v3 mit Let's Encrypt (ACME HTTP-01)
- GitHub Actions: Build → Push zu GHCR → SSH-Deploy (`docker compose pull && up`)
- `pg_dump`-Cron täglich, Retention 30 Tage, via Tailscale an Offsite-Backup
- Uptime Kuma + Telegram-Alerts

Konkrete Playbooks und Compose-Files werden pro Projekt aus dem
Template-Projekt `compleneo-sollevo/deploy-playbooks` übernommen (noch
nicht existent — TODO).
