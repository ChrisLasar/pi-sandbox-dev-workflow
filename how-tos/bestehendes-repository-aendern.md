# Ein bestehendes Repository mit Pi ändern

Pi arbeitet in einer lokalen `sbx`-Sandbox im Clone-Modus. Der lokale Arbeitsbaum bleibt unverändert, bis du die Ergebnisse über Git übernimmst. Du prüfst die Änderung in VS Code und pushst sie selbst nach GitHub.

## Einmalig pro Rechner: `sbx` und OpenRouter einrichten

Wenn Pi auf diesem Rechner bereits über OpenRouter funktioniert, überspringe diesen Abschnitt.

1. Installiere Git und [Docker Sandboxes (`sbx`)](https://docs.docker.com/ai/sandboxes/install/) auf dem Host. Melde dich dort mit `sbx login` bei Docker an. Pi selbst musst du auf dem Host nicht installieren.
2. Erstelle unter [OpenRouter → API Keys](https://openrouter.ai/settings/keys) einen API-Schlüssel für den neuen Rechner und lege bei Bedarf ein Ausgabenlimit fest.
3. Hinterlege den Schlüssel **auf dem Host**. Das hier verwendete Pi-Kit deklariert OpenRouter nicht als Anbieter für die Zugangsdaten des `sbx`-Proxys. Verwende deshalb ein [benutzerdefiniertes `sbx`-Secret](https://docs.docker.com/reference/cli/sbx/secret/set-custom/):

   ```bash
   sbx secret set-custom --host openrouter.ai --env OPENROUTER_API_KEY --header Authorization
   ```

   Gib den Schlüssel erst an der interaktiven Eingabeaufforderung ein. Das Secret steht standardmäßig allen lokalen Sandboxes zur Verfügung, ist aber an `openrouter.ai` gebunden. In der Sandbox erhält Pi nur einen Platzhalter; der Proxy ersetzt ihn im `Authorization`-Header. Hinterlege den echten Schlüssel weder in Pi noch in der Projektkonfiguration. Das Secret wird beim Erstellen der Sandbox übernommen: Eine bereits vorhandene Sandbox muss neu angelegt werden, damit sie die Umgebungsvariable `OPENROUTER_API_KEY` mit dem Platzhalter erhält.
4. Richte die globale Sandbox-Konfiguration ein. Klone dieses Repository an einen festen Ort, etwa nach `~/dev/pi-sandbox-dev-workflow`, und verlinke die globale Konfiguration sowie die Kits in dein Home-Verzeichnis:

   ```bash
   ln -s ~/dev/pi-sandbox-dev-workflow/sbxenv.global.yaml ~/.sbxenv.yaml
   ln -s ~/dev/pi-sandbox-dev-workflow/sandbox ~/.sbx-kits
   ```

   `sbx env` lädt `~/.sbxenv.yaml` automatisch, wenn du keinen Pfad angibst. Die Kits referenziert die globale Konfiguration über `${{ env.fileDir }}/.sbx-kits/...`; `env.fileDir` ist das Verzeichnis der Datei, also dein Home-Verzeichnis. Deshalb müssen die Symlinks dort liegen und dürfen nicht durch Kopien ersetzt werden. Änderungen an `sbxenv.global.yaml` oder den Kits wirken so sofort in allen Projekten.
5. Erlaube der Sandbox, Text in die Host-Zwischenablage zu schreiben. Ohne diese Einstellung schlägt Pis `/copy` mit `Clipboard unavailable: install wl-clipboard ...` fehl, und auch das Kopieren per Mausauswahl in Pi funktioniert nicht:

   ```bash
   sbx settings set clipboard.textCopy true
   ```

   Die Einstellung gilt für alle lokalen Sandboxes und auch für bereits laufende Sandboxes. Sie erlaubt Prozessen in der Sandbox, den Text der Host-Zwischenablage zu ersetzen; prüfe den Inhalt vor dem Einfügen, wenn du nicht vertrauenswürdigen Code ausführst. Für die native Terminalauswahl in Ghostty kannst du zusätzlich `Shift` beim Markieren gedrückt halten.

## 1. Ausgangsstand vorbereiten

Öffne ein Terminal im Stamm des lokalen Git-Repositorys. Prüfe mit `git status`, ob du auf dem gewünschten Basisbranch bist, und aktualisiere ihn bei Bedarf. Im Beispiel heißt er `main`. Nicht committe Änderungen werden nicht in den Sandbox-Klon übernommen. Wenn Pi sie als Grundlage braucht, committe sie vorher auf dem Basisbranch.

## 2. Sandbox anlegen und Pi starten

Die globale Konfiguration [`sbxenv.global.yaml`](../sbxenv.global.yaml) gilt automatisch für jedes Projekt. Projektspezifische Einstellungen sind optional: Kopiere bei Bedarf [`sbxenv.project.yaml`](../sbxenv.project.yaml) als `sbxenv.yaml` in den Projektstamm und ergänze dort nur, was dieses Projekt zusätzlich braucht (z. B. `env`, `ports`, zusätzliche `kits` oder `sandboxOptions`). Projektspezifische Werte überschreiben einzelne globale Werte; Listen wie `kits` werden ergänzt.

Führe die folgenden Befehle auf dem Host aus dem Projektstamm aus – **ohne Pfadangabe**, denn ein expliziter Pfad überspringt `~/.sbxenv.yaml`:

```bash
sbx env plan --name meine-aenderung
sbx env run --name meine-aenderung
```

Prüfe den Plan vor der Freigabe: Er muss `clone: true` anzeigen. Das [OpenRouter-Mixin](../sandbox/openrouter/openrouter.yaml) erlaubt der Sandbox zur Laufzeit den Zugriff auf `openrouter.ai:443`. Eine manuelle Freigabe per `sbx policy allow` ist nicht nötig.

Die Kit-Konfiguration wird beim Erstellen der Sandbox übernommen. Für eine bestehende Sandbox verwende entweder einen neuen Namen oder hole zuerst alle benötigten Commits auf den Host und erstelle die Sandbox danach neu (siehe Schritt 4).

`sbx env run` startet Pi direkt. Wähle in Pi mit `/model` ein Modell **unter dem Anbieter `openrouter`** aus. Wenn der Schlüssel auf dem Host hinterlegt ist, brauchst du in Pi kein `/login`. Prüfe die Verbindung mit einem kurzen Prompt ohne Projektinhalte, etwa „Antworte nur mit OK.“

Das offizielle Pi-Kit liefert Pi, Node.js und npm. Das Mixin `sbx/pi-sessions:latest` bindet Pi-Sitzungen, Erweiterungen, Skills, Prompts und Themes an das Host-Verzeichnis, sodass sie beim Entfernen der Sandbox erhalten bleiben. Das lokale Mixin [`pi-packages`](../sandbox/pi-packages/pi-packages.yaml) installiert beim Erstellen jeder Sandbox das Pi-Package `@juicesharp/rpiv-ask-user-question` mit `pi install`; dafür erlaubt es `registry.npmjs.org:443` in der Installationsphase. Die Packages liegen im Sandbox-Profil unter `/home/agent/.pi/agent`; Änderungen an der Package-Liste wirken erst in einer neu erstellten Sandbox. Das lokale Python-Mixin ergänzt Python 3 und `venv` aus Debian. TypeScript, Frameworks und Testwerkzeuge bleiben Projektabhängigkeiten. Halte dich an die Versionen und Lockfiles des jeweiligen Projekts (z. B. `npm ci` mit npm-Lockfile und `python3 -m venv .venv` für eine Python-Umgebung).

### Optional: Pi-Websuche für ein Projekt

Füge das lokale Mixin [`pi-web-access`](../sandbox/pi-web-access/pi-web-access.yaml) in der `sbxenv.yaml` des Projekts hinzu. Ersetze den Pfad durch den absoluten Pfad zu deinem Home-Verzeichnis; `${{ env.fileDir }}` bezeichnet in der Projektdatei das Projektverzeichnis, nicht das Home-Verzeichnis:

```yaml
schemaVersion: "1"
kits:
  - /Users/DEIN-NAME/.sbx-kits/pi-web-access
```

Prüfe anschließend mit `sbx env plan --name meine-aenderung`, ob das Kit zusätzlich zu den globalen Kits aufgeführt ist, und erstelle eine neue Sandbox. Das Kit installiert [`pi-web-access`](https://pi.dev/packages/pi-web-access) und erlaubt während der Installation `registry.npmjs.org:443`. Zur Laufzeit gibt es folgende Ziele frei:

- `mcp.exa.ai:443` für die standardmäßige Exa-Suche ohne API-Schlüssel.
- `html.duckduckgo.com:443` für DuckDuckGo ohne API-Schlüssel. DuckDuckGo muss in der Suchanfrage ausdrücklich als Anbieter gewählt oder in `searchRouting` konfiguriert werden; die automatische Anbieterauswahl verwendet es nicht.
- `github.com:443`, `api.github.com:443` und `raw.githubusercontent.com:443` für GitHub-Repositories, Issues, Pull Requests und öffentliche Dateien. Private Inhalte benötigen passende Zugangsdaten.
- `youtube.com:443`, `www.youtube.com:443`, `m.youtube.com:443`, `youtu.be:443` und `img.youtube.com:443` für YouTube-URLs und Vorschaubilder sowie `generativelanguage.googleapis.com:443` für die Videoanalyse über die Gemini-API.

Für die YouTube-Videoanalyse reicht die Netzwerkfreigabe allein nicht: Hinterlege einen Gemini-API-Schlüssel auf dem Host und erstelle danach die Sandbox neu:

```bash
sbx secret set-custom --host generativelanguage.googleapis.com --env GEMINI_API_KEY --header x-goog-api-key
```

Gib den Schlüssel nur an der interaktiven Eingabeaufforderung ein. Das Secret gilt standardmäßig für alle lokalen Sandboxes, ist aber an den Gemini-Host gebunden; in der Sandbox steht nur ein Platzhalter. Die Bildextraktion aus YouTube-Videos benötigt zusätzlich `yt-dlp`, `ffmpeg` und möglicherweise weitere Freigaben für Video-Hosts; das Kit installiert diese Werkzeuge nicht.

Die Freigaben gelten für die gesamte Sandbox. Suchanfragen und bei der Videoanalyse auch Video-URLs und Prompts werden an externe Anbieter übertragen; verwende keine vertraulichen Inhalte und beachte mögliche Kosten. Direkte Seitenabrufe anderer Domains, zusätzliche GitHub-Ziele und andere Suchanbieter benötigen gegebenenfalls weitere Netzwerkfreigaben. Auch eine Exa-Suche mit API-Schlüssel verwendet `api.exa.ai` statt des freigegebenen MCP-Endpunkts. Gib weitere Ziele nur bewusst frei. Teste die Suche in Pi mit einem öffentlichen, unverfänglichen Begriff.

### Hinweis für Apple Silicon (z. B. MacBook Air M1 mit 16 GB RAM)

- [Docker Sandboxes](https://docs.docker.com/ai/sandboxes/install/) benötigt auf dem Mac Apple Silicon und macOS 14 oder neuer, aber kein Docker Desktop. Das OpenRouter-Modell läuft remote; auf dem Mac brauchen vor allem die Sandbox, VS Code und Builds oder Tests Ressourcen.
- Starte mit einer Sandbox im Clone-Modus und den Standardwerten. Bleibt der Speicherdruck in der macOS-Aktivitätsanzeige länger gelb oder rot, stoppe zuerst ungenutzte Sandboxes. Falls nötig, probiere bei einer neuen Sandbox für leichte Projekte testweise `sandboxOptions.memory: 4g` und `sandboxOptions.cpus: 4` in einer [lokalen Override-Datei](https://docs.docker.com/ai/sandboxes/configuration/environment-files/#combine-team-defaults-and-personal-settings) statt in der gemeinsamen Konfiguration.
- Achte bei nativen Abhängigkeiten auf `linux/arm64`. Installiere Node- und Python-Abhängigkeiten in der Sandbox, statt `node_modules` oder `.venv` vom Mac zu übernehmen.

### Optional: Web-Vorschau öffnen

Starte den Dev-Server in der Sandbox so, dass er auf `0.0.0.0` lauscht, etwa mit `npm run dev -- --host 0.0.0.0` bei Vite. Gib den Port bei laufender Sandbox auf dem Host frei:

```bash
sbx port publish meine-aenderung 127.0.0.1:5173:5173
```

Öffne `http://127.0.0.1:5173` im Browser. Passe die Portnummer an das Projekt an.

## 3. Änderung in der Sandbox umsetzen

Gib Pi Ziel und Akzeptanzkriterien. Ergänze den Arbeitsauftrag zum Beispiel so:

> Erstelle `feat/meine-aenderung` auf Basis von `main`. Setze nur die beschriebene Änderung um, aktualisiere die betroffene Dokumentation und führe die relevanten Prüfungen aus. Nenne die gelaufenen Prüfungen und offenen Punkte. Pushe nicht nach GitHub.

### In der Sandbox committen

Bleib in der laufenden Pi-Sitzung. Du kannst Pi den Commit überlassen oder Git selbst ausführen.

**Pi beauftragen:**

> Prüfe `git status` und den Diff. Nimm nur die Dateien für diese Änderung in den Commit auf und committe sie auf `feat/meine-aenderung`. Nenne mir den Branch und den Commit-Hash. Pushe nicht nach GitHub.

**Selbst committen:** Gib die folgenden Zeilen einzeln in Pi ein. Mit `!` führst du den Befehl direkt in der Sandbox aus, statt ihn als Auftrag ans Modell zu schicken. Prüfe mit `git status`, ob du auf `feat/meine-aenderung` bist. Ersetze `pfad/zur/datei` durch den tatsächlichen Pfad und prüfe vor dem Commit mit `git diff --cached`, ob nur die gewünschten Änderungen vorgemerkt sind.

```text
!git status
!git diff
!git add -- pfad/zur/datei
!git diff --cached
!git commit -m "Änderung kurz beschreiben"
!git log -1 --oneline
```

Der Commit liegt zunächst nur im Sandbox-Klon. Übernimm ihn im nächsten Schritt auf den Host.

## 4. Ergebnis auf den Host holen und prüfen

Lass die Sandbox laufen. Hole den Branch in einem Terminal **auf dem Host**, nicht in der Sandbox:

```bash
git fetch sandbox-meine-aenderung
git switch --no-track -c feat/meine-aenderung sandbox-meine-aenderung/feat/meine-aenderung
```

Der lokale Branch darf noch nicht existieren. `--no-track` verhindert, dass er das kurzlebige Sandbox-Remote als Upstream verwendet. Per `git fetch` kommen nur committe Änderungen an.

Vergleiche den Branch in VS Code mit `main` (siehe unten) und wiederhole die für die Abnahme nötigen Prüfungen.

### Branch in VS Code mit `main` vergleichen

1. Öffne den Projektordner in VS Code und die Ansicht **Quellcodeverwaltung** (`Ctrl+Shift+G` bzw. `⌃⇧G`).
2. Klappe im **Quellcodeverwaltungsdiagramm** (Source Control Graph) den obersten Commit von `feat/meine-aenderung` auf oder klicke ihn mit der rechten Maustaste an.
3. Wähle **Vergleichen mit…** und dann `main` (lokaler Branch) oder `origin/main` (Remote-Stand) aus. Ist `main` auf dem Host veraltet, hole ihn vorher mit `git fetch origin` auf den aktuellen Stand.
4. VS Code öffnet einen Multi-Datei-Diff mit `main` links und dem Branch-Commit rechts. Klicke eine Datei an, um den Detail-Diff zu sehen. Angezeigt werden die Änderungen seit dem gemeinsamen Vorfahren (Merge Base); der Vergleich wechselt keinen Branch und verändert keine Arbeitsdateien.

Die Aktion **Vergleich mit Mergebasis** ist hier nicht geeignet: VS Code leitet die Basis aus dem Branch-Ursprung ab und vergleicht dann mit dem Sandbox-Remote statt mit `main`.

Wenn alles passt, pushe den Branch selbst und öffne bei Bedarf einen Pull Request:

```bash
git push -u origin feat/meine-aenderung
```

Wenn alle benötigten Commits auf dem Host vorliegen, stoppe die Sandbox mit `sbx stop meine-aenderung` und entferne die Umgebung mit `sbx env rm --name meine-aenderung` (ebenfalls aus dem Projektstamm, ohne Pfadangabe). Dabei wird auch das Sandbox-Remote entfernt.

Weitere Details: [Docker-Dokumentation zum Clone-Modus](https://docs.docker.com/ai/sandboxes/workflows/git/#clone-mode).
