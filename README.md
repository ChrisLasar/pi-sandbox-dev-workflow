# pi-sandbox-dev-workflow

How-tos für einzelne Arbeitsschritte im persönlichen Entwicklungsworkflow mit Pi und `sbx`. Das Repository dient als Einstieg für die Einrichtung auf neuen Rechnern und als Ablage für Basisskripte. Das Setup bleibt möglichst einfach und wächst erst bei konkretem Bedarf.

Agenten arbeiten in `sbx`: standardmäßig mit `--clone`, im Direct-Modus nur für kurzlebige Projekte und Experimente. Der Anwender prüft und validiert die Ergebnisse in VS Code und pusht sie anschließend selbst nach GitHub.

Die [Projektanweisungen für Agenten](./AGENTS.md) halten diesen Arbeitsablauf für Pi und GitHub Copilot fest. Dort stehen auch die [offiziellen Online-Dokumentationen für `sbx` und Pi](./AGENTS.md#offizielle-online-dokumentation-für-agenten) als direkt lesbare Markdown-Quellen.

## How-tos

- [Neuen Rechner für `sbx` und OpenRouter einrichten](./how-tos/rechner-einrichten.md)
- [Ein bestehendes Repository mit Pi ändern](./how-tos/bestehendes-repository-aendern.md)
- [Test sandbox changes before installing them](./how-tos/test-sandbox.md)
