# Rechner für Pi und `sbx` einrichten

Diese Einrichtung ist einmalig pro Rechner nötig. Danach kannst du [ein bestehendes Repository mit Pi ändern](./bestehendes-repository-aendern.md).

1. Installiere Git und [Docker Sandboxes (`sbx`)](https://docs.docker.com/ai/sandboxes/install/) auf dem Host und melde dich mit `sbx login` bei Docker an. Pi muss nicht auf dem Host installiert werden.
2. Erstelle unter [OpenRouter → API Keys](https://openrouter.ai/settings/keys) einen API-Schlüssel und lege bei Bedarf ein Ausgabenlimit fest. Hinterlege ihn **auf dem Host**:

   ```bash
   sbx secret set-custom --host openrouter.ai --env OPENROUTER_API_KEY --header Authorization
   ```

   Gib den Schlüssel erst an der interaktiven Eingabeaufforderung ein. Das Secret gilt standardmäßig für alle lokalen Sandboxes, ist aber an `openrouter.ai` gebunden. Pi erhält nur einen Platzhalter; der Proxy ersetzt ihn im `Authorization`-Header. Hinterlege den echten Schlüssel weder in Pi noch in der Projektkonfiguration. Das Secret wird beim Erstellen übernommen; vorhandene Sandboxes müssen dafür neu angelegt werden.
3. Klone dieses Repository an einen festen Ort, etwa `~/dev/pi-sandbox-dev-workflow`, und verlinke die globale Konfiguration und die Kits:

   ```bash
   ln -s ~/dev/pi-sandbox-dev-workflow/sbxenv.global.yaml ~/.sbxenv.yaml
   ln -s ~/dev/pi-sandbox-dev-workflow/sandbox ~/.sbx-kits
   ```

   `sbx env` lädt `~/.sbxenv.yaml` automatisch, wenn du keinen Pfad angibst. Die Kit-Pfade verwenden `${{ env.fileDir }}`, also das Verzeichnis der Konfigurationsdatei im Home-Verzeichnis. Deshalb müssen die Symlinks dort liegen und dürfen nicht durch Kopien ersetzt werden. Änderungen an Kits gelten erst beim Erstellen einer Sandbox.
4. Erlaube der Sandbox, Text in die Host-Zwischenablage zu schreiben, damit Pis `/copy` und die Mausauswahl funktionieren:

   ```bash
   sbx settings set clipboard.textCopy true
   ```

   Die Einstellung gilt für alle lokalen Sandboxes, auch für bereits laufende. Prozesse in der Sandbox können damit den Text der Host-Zwischenablage ersetzen. Prüfe den Inhalt vor dem Einfügen, wenn du nicht vertrauenswürdigen Code ausführst. In Ghostty kannst du für die native Terminalauswahl zusätzlich `Shift` beim Markieren gedrückt halten.
