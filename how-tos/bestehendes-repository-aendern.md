# Ein bestehendes Repository mit Pi ändern

Pi arbeitet in einer lokalen `sbx`-Sandbox im Clone-Modus. Der lokale Arbeitsbaum bleibt unverändert, bis du die Ergebnisse über Git übernimmst. Du prüfst die Änderung in VS Code und pushst sie selbst nach GitHub.

## 1. Ausgangsstand vorbereiten

Öffne ein Terminal im Stamm des lokalen Git-Repositorys. Prüfe mit `git status`, ob du auf dem gewünschten Basisbranch bist, und aktualisiere ihn bei Bedarf. Im Beispiel heißt er `main`. Nicht committe Änderungen werden nicht in den Sandbox-Klon übernommen. Wenn Pi sie als Grundlage braucht, committe sie vorher auf dem Basisbranch.

## 2. Sandbox anlegen und Pi starten

Kopiere für ein anderes Projekt die [`sbxenv.yaml`](../sbxenv.yaml) und den Ordner [`sandbox/python`](../sandbox/python) in dessen Repository-Stamm. Starte auf dem Host aus diesem Stamm (getestet mit `sbx` v0.56.0):

```bash
sbx env plan --name meine-aenderung .
sbx env run --name meine-aenderung .
```

Prüfe den Plan vor der Freigabe: Er muss `clone: true` anzeigen. `sbx env run` startet Pi direkt. Falls noch kein Modellanbieter eingerichtet ist, melde dich mit `/login` in Pi an. Lege keine Zugangsdaten in der Konfiguration ab.

Das offizielle Pi-Kit liefert Pi, Node.js und npm. Das lokale Python-Mixin ergänzt Python 3 und `venv` aus Debian. TypeScript, Frameworks und Testwerkzeuge bleiben Projektabhängigkeiten. Halte dich an die Versionen und Lockfiles des jeweiligen Projekts (z. B. `npm ci` mit npm-Lockfile und `python3 -m venv .venv` für eine Python-Umgebung).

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

Vergleiche den Branch in VS Code mit `main` und wiederhole die für die Abnahme nötigen Prüfungen. Wenn alles passt, pushe den Branch selbst und öffne bei Bedarf einen Pull Request:

```bash
git push -u origin feat/meine-aenderung
```

Wenn alle benötigten Commits auf dem Host vorliegen, stoppe die Sandbox mit `sbx stop meine-aenderung` und entferne die Umgebung mit `sbx env rm --name meine-aenderung .`. Dabei wird auch das Sandbox-Remote entfernt.

Weitere Details: [Docker-Dokumentation zum Clone-Modus](https://docs.docker.com/ai/sandboxes/workflows/git/#clone-mode).
