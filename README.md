---
title: Startseite
nav_order: 1
permalink: /
---

# pi-sandbox-dev-workflow

How-tos für einzelne Arbeitsschritte im persönlichen Entwicklungsworkflow mit Pi und `sbx`. Das Repository dient als Einstieg für die Einrichtung auf neuen Rechnern und als Ablage für Basisskripte. Das Setup bleibt möglichst einfach und wächst erst bei konkretem Bedarf.

Agenten arbeiten in `sbx`: standardmäßig mit `--clone`, im Direct-Modus nur für kurzlebige Projekte und Experimente. Der Anwender prüft und validiert die Ergebnisse in VS Code und pusht sie anschließend selbst nach GitHub.

Die [Projektanweisungen für Agenten](https://github.com/ChrisLasar/pi-sandbox-dev-workflow/blob/main/AGENTS.md) halten diesen Arbeitsablauf für Pi und GitHub Copilot fest. Dort stehen auch die [offiziellen Online-Dokumentationen für `sbx` und Pi](https://github.com/ChrisLasar/pi-sandbox-dev-workflow/blob/main/AGENTS.md#offizielle-online-dokumentation-für-agenten) als direkt lesbare Markdown-Quellen.

## How-tos

- [Neuen Rechner für `sbx` und OpenRouter einrichten](./how-tos/rechner-einrichten.md)
- [Ein bestehendes Repository mit Pi ändern](./how-tos/bestehendes-repository-aendern.md)
- [Test sandbox changes before installing them](./how-tos/test-sandbox.md)

## Dokumentationswebsite

Wähle im GitHub-Repository einmalig unter **Settings → Pages → Build and deployment → Source** die Option **GitHub Actions**. Danach baut und veröffentlicht der Workflow **Dokumentation veröffentlichen** die Website bei jedem Push auf `main`. Für den ersten Lauf nach der Aktivierung kannst du den Workflow unter **Actions** auch manuell auf `main` starten.

Für eine lokale Vorschau im VS-Code-Terminal brauchst du Ruby 3.3 und Bundler:

```bash
bundle install
bundle exec jekyll serve
```

Öffne anschließend <http://localhost:4000/>. Jekyll verwendet diese README als Startseite. Gib neuen How-tos in `how-tos/` einen YAML-Kopf mit `title` und `nav_order`, damit sie in der Seitennavigation erscheinen. Links zwischen Markdown-Seiten bleiben relativ und behalten die Endung `.md`.
