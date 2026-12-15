# Projektanweisungen für Agenten

## Zweck des Repositories

Dieses Repository dokumentiert den persönlichen Workflow für die agentische Entwicklung mit Pi als How-tos für einzelne Arbeitsschritte. Dazu gehören die Einrichtung auf neuen Rechnern und kleine Basisskripte für wiederkehrende Aufgaben. Aktualisiere bei Änderungen an einem Skript auch das zugehörige How-to.

Halte das Setup möglichst einfach: Bevorzuge wenige Voraussetzungen und kurze, nachvollziehbare Schritte. Füge Werkzeuge, Abhängigkeiten, Konfiguration oder Automatisierung erst hinzu, wenn sie eine konkrete Anforderung erfüllen, die sich mit dem bestehenden Setup nicht sinnvoll abdecken lässt.

## Arbeitsablauf

1. Der dokumentierte `sbx`-Workflow ist dafür gedacht, dass der Entwickler Pi ausdrücklich in der Sandbox startet und interaktiv in der Pi-Shell arbeitet. In diesem Workflow ist `--clone` für reguläre Projektarbeit vorgesehen; der Direct-Modus ist nur für kurzlebige Projekte oder Experimente gedacht. Änderungen an diesem Repository dürfen direkt im vorhandenen Arbeitsbaum erfolgen. Lege dafür nicht eigens eine `sbx`-Sandbox an, sofern der Anwender das nicht ausdrücklich verlangt.
2. Bereite Änderungen so vor, dass der Anwender sie in VS Code prüfen und validieren kann. Gib an, welche Prüfungen gelaufen sind und was noch offen ist.
3. Der Anwender validiert die Ergebnisse in VS Code und pusht sie anschließend selbst nach GitHub. Agenten übernehmen den Push nicht.

## Offizielle Online-Dokumentation für Agenten

Nutze bevorzugt die direkten Markdown-Links, um einzelne Themen ohne HTML-Navigation nachzuschlagen.

- **`sbx` (Docker Sandboxes):** [Übersicht](https://docs.docker.com/ai/sandboxes.md), [CLI-Referenz](https://docs.docker.com/reference/cli/sbx.md) und [`sbx create` mit `--clone`](https://docs.docker.com/reference/cli/sbx/create.md). Weitere Themen stehen im [Docker-Dokumentationsindex für LLMs](https://docs.docker.com/llms.txt).
- **Pi:** [README des Coding Agents](https://raw.githubusercontent.com/earendil-works/pi/main/packages/coding-agent/README.md) als Einstieg und [Einstellungen](https://raw.githubusercontent.com/earendil-works/pi/main/packages/coding-agent/docs/settings.md) als direkte Markdown-Referenz.
