---
name: Dokumentations-Index
description: Zentrale Navigation für alle Dokumentationen im app-shell-template
type: index
tags: [docs, navigation, index, uebersicht, appshell, template]
---

# Dokumentation — app-shell-template

Dies ist das **Golden-Example-Template**. Nach dem Bootstrap mit
`init-app-shell` oder manueller Substitution wird dieser Doku-Ordner zur
Basis für die projekt-spezifische Dokumentation.

## Architektur & Setup

| Dokument | Beschreibung |
|----------|-------------|
| [architecture.md](./architecture.md) | System-Architektur, Tech-Stack, Datenfluss |
| [setup.md](./setup.md) | Lokales Dev-Environment starten |
| [templating.md](./templating.md) | Rebrand-Anleitung: Template → neues Projekt |
| [roadmap.md](./roadmap.md) | Template-Roadmap (geplante Verbesserungen) |

## Auth & Sicherheit

| Dokument | Beschreibung |
|----------|-------------|
| [auth/README.md](./auth/README.md) | Übersicht Auth-System, User-Status, Code-Dateien |
| [auth/01-registrierung.md](./auth/01-registrierung.md) | Whitelist-Registrierung: Admin legt Email an, User registriert sich |
| [auth/02-login-flow.md](./auth/02-login-flow.md) | Login + 2FA Flow (TOTP, Recovery Codes) |
| [auth/03-admin-funktionen.md](./auth/03-admin-funktionen.md) | User einladen, TOTP Reset, Deaktivierung |

## RBAC

| Dokument | Beschreibung |
|----------|-------------|
| [rbac/README.md](./rbac/README.md) | RBAC-Architektur, Status, Code-Dateien |
| [rbac/01-rollenkatalog.md](./rbac/01-rollenkatalog.md) | Rollen: admin, user (erweiterbar) |
| [rbac/02-permission-katalog.md](./rbac/02-permission-katalog.md) | Permissions, Rollen-Matrix, Endpoint-Mapping |
| [rbac/03-backend-implementation.md](./rbac/03-backend-implementation.md) | PermissionService, RequirePermission, Dependency Chain |

## Deployment

| Dokument | Beschreibung |
|----------|-------------|
| [deployment/README.md](./deployment/README.md) | Platzhalter — wird gefüllt sobald Prod-Setup ansteht |

## Projekt-Root

| Datei | Beschreibung |
|-------|-------------|
| [../CLAUDE.md](../CLAUDE.md) | AI-Instruktionen: Tech-Stack, Konventionen, Auth-Flow |
| [../README.md](../README.md) | Quick Start + Seed-Zugang |
