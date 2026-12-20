---
title: Repository ändern
nav_order: 3
render_with_liquid: false
---

# Ein bestehendes Repository mit Pi ändern

Pi arbeitet in einer lokalen `sbx`-Sandbox im Clone-Modus. Der lokale Arbeitsbaum bleibt unverändert, bis du die Ergebnisse über Git übernimmst. Du prüfst die Änderung in VS Code und pushst sie selbst nach GitHub.

Voraussetzung: [Rechner für Pi und `sbx` einrichten](./rechner-einrichten.md).

## Wie die Git-Repositories zusammenspielen

```mermaid
sequenceDiagram
    actor Nutzer as Anwender
    participant GitHub as GitHub (origin)
    participant Host as Host-Repository
    participant Sandbox as Sandbox-Klon

    Note over GitHub,Host: GitHub und Host bestehen bereits
    Nutzer->>Host: Basisbranch vorbereiten
    opt Remote-Stand aktualisieren
        Host->>GitHub: git fetch origin
        GitHub-->>Host: Commits und Remote-Branchreferenzen
    end
    Nutzer->>Host: sbx env run --name <meine-aenderung>
    Host->>Sandbox: Sandbox und separaten Klon erstellen
    Note over Host: sbx richtet das Sandbox-Remote ein
    Nutzer->>Sandbox: Pi beauftragen
    Sandbox->>Sandbox: Dateien ändern und committen
    Nutzer->>Host: git fetch sandbox-<meine-aenderung>
    Host->>Sandbox: Commits und Branchreferenzen abrufen
    Sandbox-->>Host: Committete Änderungen
    Nutzer->>Host: git switch: lokalen Branch auschecken
    Nutzer->>Host: Änderungen prüfen und git push ausführen
    Host->>GitHub: Branch übertragen
    Nutzer->>Host: sbx stop und sbx env rm
    Host->>Sandbox: Sandbox und Klon entfernen
    Note over Host: Sandbox-Remote entfernt, lokaler Branch bleibt erhalten
    Note over GitHub: Gepushter Branch bleibt erhalten
```

- **GitHub und Host:** Das GitHub-Repository und dein Host-Repository existieren unabhängig von der Sandbox, etwa nachdem du das Projekt auf dem Host geklont hast. Sie bleiben beim Entfernen der Sandbox erhalten. `origin` bezeichnet üblicherweise das GitHub-Repository; es ist eine Remote-Konfiguration, keine weitere lokale Kopie. `git fetch origin` aktualisiert Remote-Branchreferenzen, nicht automatisch den lokalen Branch `main`.
- **Sandbox:** `sbx env run` erstellt beim ersten Start einen separaten Klon des Host-Repositories. Pi bearbeitet und committet dort; spätere Änderungen werden nicht automatisch zwischen Host und Sandbox synchronisiert. Ein erneuter Start einer bestehenden Sandbox verwendet den vorhandenen Klon. Der Klon übernimmt standardmäßig auch Netzwerk-Remotes wie `origin`; im beschriebenen Ablauf wird trotzdem erst vom Host gepusht.
- **Sandbox-Remote:** Beim Erstellen richtet `sbx` im Host-Repository `sandbox-<meine-aenderung>` als Verbindung zum Klon ein, nicht als weiteres Arbeitsverzeichnis. `git fetch` überträgt Commits und Remote-Branchreferenzen, ändert aber noch keine Dateien im Host-Arbeitsverzeichnis. `git switch` erstellt den lokalen Branch und checkt ihn aus. Erst `git push` überträgt ihn in diesem Ablauf nach GitHub.
- **Aufräumen:** `sbx stop` hält die Sandbox an, löscht ihren Klon aber nicht; das Sandbox-Remote ist bis zum nächsten Start nicht erreichbar. `sbx env rm` entfernt Sandbox, Klon und Sandbox-Remote. Sichere vorher alle benötigten Commits auf einem lokalen Branch: Nur in der Sandbox vorhandene Commits und nicht committete Änderungen gehen beim Entfernen verloren. Der Host-Branch und bereits nach GitHub gepushte Commits bleiben erhalten.

**Wichtig:** Nicht committete Host-Änderungen werden nicht in den Klon übernommen. Das Host-Repository ist in der Sandbox jedoch zusätzlich unter `/run/sandbox/source` lesbar eingebunden; auch nicht committete Dateien können dort gelesen werden. Der Klon ist kein mit dem Host verknüpfter Git-Worktree.

## 1. Ausgangsstand vorbereiten

Öffne ein Terminal im Stamm des lokalen Git-Repositorys. Prüfe mit `git status`, ob du auf dem gewünschten Basisbranch bist, und aktualisiere ihn bei Bedarf. Im Beispiel heißt er `main`. Nicht committe Änderungen werden nicht in den Sandbox-Klon übernommen. Wenn Pi sie als Grundlage braucht, committe sie vorher auf dem Basisbranch.

## 2. Sandbox anlegen und Pi starten

Die globale Konfiguration [`sbxenv.global.yaml`](https://github.com/ChrisLasar/pi-sandbox-dev-workflow/blob/main/sbxenv.global.yaml) gilt automatisch für jedes Projekt. Projektspezifische Einstellungen sind optional: Kopiere bei Bedarf [`sbxenv.project.yaml`](https://github.com/ChrisLasar/pi-sandbox-dev-workflow/blob/main/sbxenv.project.yaml) als `sbxenv.yaml` in den Projektstamm und ergänze dort nur, was dieses Projekt zusätzlich braucht (z. B. `env`, `ports`, zusätzliche `kits` oder `sandboxOptions`). Projektspezifische Werte überschreiben einzelne globale Werte; Listen wie `kits` werden ergänzt.

Ersetze in allen Befehlen `<meine-aenderung>` einschließlich der spitzen Klammern durch deinen Sandbox-Namen, etwa `login-formular`. Führe die Befehle auf dem Host im Projektstamm aus – **ohne Pfadangabe**, denn ein expliziter Pfad überspringt `~/.sbxenv.yaml`:

```bash
sbx env plan --name <meine-aenderung>
sbx env run --name <meine-aenderung>
```

Prüfe den Plan vor der Freigabe: Er muss `clone: true` anzeigen. Die globale Konfiguration ergänzt Pi um Sitzungen, Pakete, Python und OpenRouter-Zugriff. Pi-Sitzungen und persönliche Einstellungen bleiben auf dem Host beim Entfernen der Sandbox erhalten. Welche Pakete installiert und Netzwerkziele freigegeben werden, steht in den [lokalen Kits](https://github.com/ChrisLasar/pi-sandbox-dev-workflow/tree/main/sandbox). Projektabhängigkeiten installierst du gemäß den Versionen und Lockfiles des Projekts in der Sandbox.

Kit-Konfiguration und Secrets werden beim Erstellen übernommen. Für Änderungen daran verwende einen neuen Sandbox-Namen oder hole zuerst alle benötigten Commits auf den Host und erstelle die Sandbox neu (siehe Schritt 4).

`sbx env run` startet Pi direkt. Wähle mit `/model` ein Modell **unter dem Anbieter `openrouter`** aus. Ist der Schlüssel auf dem Host hinterlegt, brauchst du kein `/login`. Prüfe die Verbindung mit einem kurzen Prompt ohne Projektinhalte, etwa „Antworte nur mit OK.“

Optionale Hinweise zu [Websuche](#pi-websuche-für-ein-projekt), [Web-Vorschau](#web-vorschau-öffnen) und [Apple Silicon](#apple-silicon) stehen am Ende.

## 3. Änderung in der Sandbox umsetzen

Gib Pi Ziel und Akzeptanzkriterien. Ergänze den Arbeitsauftrag zum Beispiel so:

> Erstelle den Git Branch `feat/<meine-aenderung>` auf Basis von `main`. Setze nur die beschriebene Änderung um, aktualisiere die betroffene Dokumentation und führe die relevanten Prüfungen aus. Nenne die gelaufenen Prüfungen und offenen Punkte. Pushe nicht nach GitHub.

### In der Sandbox committen

Bleib in der laufenden Pi-Sitzung. Du kannst Pi den Commit überlassen oder Git selbst ausführen.

**Pi beauftragen:**

> Prüfe `git status` und den Diff. Nimm nur die Dateien für diese Änderung in den Commit auf und committe sie. Nenne mir den Branch und den Commit-Hash. Pushe nicht nach GitHub.

**Selbst committen:** Gib die folgenden Zeilen einzeln in Pi ein. Mit `!` führst du den Befehl direkt in der Sandbox aus, statt ihn als Auftrag ans Modell zu schicken. Prüfe mit `git status`, ob du auf `feat/<meine-aenderung>` bist. Ersetze `pfad/zur/datei` durch den tatsächlichen Pfad und prüfe vor dem Commit mit `git diff --cached`, ob nur die gewünschten Änderungen vorgemerkt sind.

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
git fetch sandbox-<meine-aenderung>
git switch --no-track -c feat/<meine-aenderung> sandbox-<meine-aenderung>/feat/<meine-aenderung>
```

Der lokale Branch darf noch nicht existieren. `--no-track` verhindert, dass er das kurzlebige Sandbox-Remote als Upstream verwendet. Per `git fetch` kommen nur committe Änderungen an.

Vergleiche den Branch in VS Code mit `main` (siehe unten) und wiederhole die für die Abnahme nötigen Prüfungen.

### Branch in VS Code mit `main` vergleichen

1. Öffne in VS Code die **Quellcodeverwaltung** und klicke im **Quellcodeverwaltungsdiagramm** mit der rechten Maustaste auf den obersten Commit von `feat/<meine-aenderung>`.
2. Wähle **Vergleichen mit…** und dann `main` (lokaler Branch) oder `origin/main` (Remote-Stand). Aktualisiere bei Bedarf den Remote-Stand vorher mit `git fetch origin`; der lokale Branch `main` wird dadurch nicht aktualisiert.
3. Der Multi-Datei-Diff zeigt die Änderungen seit dem gemeinsamen Vorfahren (Merge Base). Der Vergleich wechselt keinen Branch und verändert keine Arbeitsdateien.

Die Aktion **Vergleich mit Mergebasis** ist hier nicht geeignet: VS Code leitet die Basis aus dem Branch-Ursprung ab und vergleicht dann mit dem Sandbox-Remote statt mit `main`.

## 5. Nach der Prüfung entscheiden

| Was möchtest du tun? | Nächster Schritt |
| --- | --- |
| Pi soll die Änderung noch nachbessern, etwa nach einem Test oder Review. | [Auf demselben Branch nachbessern](#auf-demselben-branch-nachbessern) – auch vor dem ersten Push. |
| Die Änderung ist fertig und soll nach GitHub. | [Feature-Branch pushen](#feature-branch-pushen). |
| Die Änderung ist schon in meinem lokalen `main`. Pi soll darauf aufbauen. | [In derselben Sandbox von `main` aus weiterarbeiten](#in-derselben-sandbox-von-main-aus-weiterarbeiten). |
| Ich brauche die Sandbox nicht mehr. | [Aufräumen](#6-aufräumen). |

### Auf demselben Branch nachbessern

**In Pi:** Lass Pi auf `feat/<meine-aenderung>` nachbessern und wie in Schritt 3 committen. Lass die Sandbox laufen.

**Auf dem Host:** Prüfe mit `git status`, ob der Arbeitsbaum sauber ist. Sichere offene Änderungen zuerst. Der Branch aus Schritt 4 existiert bereits. Aktualisiere ihn, statt ihn neu anzulegen:

```bash
git fetch sandbox-<meine-aenderung>
git switch feat/<meine-aenderung>
git merge --ff-only sandbox-<meine-aenderung>/feat/<meine-aenderung>
```

`fetch` holt die neuen Commits, `merge` aktualisiert die Dateien. Prüfe und teste den neuen Stand wie in Schritt 4. Wiederhole diesen Ablauf bei Bedarf oder pushe den geprüften Branch.

### Feature-Branch pushen

**Auf dem Host:** Pushe den geprüften Branch beim ersten Mal mit:

```bash
git push -u origin feat/<meine-aenderung>
```

Danach genügt auf diesem Branch `git push`. Öffne bei Bedarf einen Pull Request. Wenn du keine weiteren Änderungen erwartest, kannst du [aufräumen](#6-aufräumen).

### In derselben Sandbox von `main` aus weiterarbeiten

Nach einem Merge auf dem Host arbeitet Pi noch auf dem alten Branch. Hole deshalb zuerst den lokalen `main` in die Sandbox. Das funktioniert auch ohne Push und ohne GitHub-Zugriff aus der Sandbox.

**1. Auf dem Host: Basis prüfen**

Prüfe mit `git status`, dass `main` ausgecheckt ist und keine Änderungen offen sind. Kontrolliere mit `git log -1 --oneline`, ob der gewünschte Stand vorliegt. Wurde der Pull Request auf GitHub gemergt, aktualisiere zuerst deinen lokalen `main`.

**2. In Pi: Neuen Branch vom Host-Stand abzweigen**

Gib die Befehle einzeln in Pi ein. Prüfe mit `!git status`, dass du auf dem bisherigen Feature-Branch bist. Sichere offene Änderungen, bevor du fortfährst.

```text
!git fetch /run/sandbox/source main
```

Nur wenn der Abruf erfolgreich war, bezeichnet `FETCH_HEAD` jetzt den `main` vom Host. Vergleiche ihn mit dem aktuellen Sandbox-Branch:

```text
!git diff FETCH_HEAD HEAD
```

Kläre unerwartete Unterschiede, damit keine benötigte Änderung fehlt. Erstelle dann vor dem nächsten `fetch` einen neuen Branch mit einem noch freien Namen:

```text
!git switch -c feat/<meine-aenderung>-fortsetzung FETCH_HEAD
```

Der alte Branch bleibt erhalten. Auch nach einem Squash-Merge startet die Fortsetzung so mit der Historie von `main`, nicht mit den alten Einzelcommits. Lass Pi auf dem neuen Branch arbeiten und committen. Lass die Sandbox laufen.

**3. Auf dem Host: Fortsetzung prüfen und übernehmen**

Wiederhole Schritt 4 mit dem neuen Branch. Der Sandbox-Name bleibt gleich. Bei sauberem Arbeitsbaum lauten die Befehle:

```bash
git fetch sandbox-<meine-aenderung>
git switch --no-track -c feat/<meine-aenderung>-fortsetzung sandbox-<meine-aenderung>/feat/<meine-aenderung>-fortsetzung
```

Vergleiche die Fortsetzung in VS Code mit `main` und teste sie. Wenn alles passt, wähle den für dein Projekt vorgesehenen Weg:

- **Pull Request:** Pushe mit `git push -u origin feat/<meine-aenderung>-fortsetzung` und öffne einen Pull Request. Nutze diesen Weg, wenn direkte Pushes auf `main` gesperrt sind.
- **Direkt in `main` übernehmen:** Prüfe, ob dein lokaler `main` aktuell ist. Wechsle mit `git switch main` auf diesen Branch und führe `git merge --ff-only feat/<meine-aenderung>-fortsetzung` aus. Teste nach erfolgreichem Merge erneut und pushe selbst mit `git push origin main`.

### Wenn `git merge --ff-only` scheitert

Der Zielbranch bleibt unverändert. Prüfe, ob auf dem Host, in der Sandbox oder auf GitHub unabhängig voneinander neue Commits entstanden sind. Kläre zuerst, wie du diese Änderungen zusammenführst, bevor du pushst.

## 6. Aufräumen

Wenn alle benötigten Commits auf dem Host vorliegen und du nicht mehr in der Sandbox weiterarbeiten möchtest, stoppe sie mit `sbx stop <meine-aenderung>` und entferne die Umgebung mit `sbx env rm --name <meine-aenderung>` (ebenfalls aus dem Projektstamm, ohne Pfadangabe). Dabei wird auch das Sandbox-Remote entfernt.

Weitere Details: [Docker-Dokumentation zum Clone-Modus](https://docs.docker.com/ai/sandboxes/workflows/git/#clone-mode).

## Optionale Hinweise

### Pi-Websuche für ein Projekt

Füge das Mixin [`pi-web-access`](https://github.com/ChrisLasar/pi-sandbox-dev-workflow/blob/main/sandbox/pi-web-access/pi-web-access.yaml) in der `sbxenv.yaml` des Projekts hinzu. Ersetze den Pfad durch den absoluten Pfad zu deinem Home-Verzeichnis; `${{ env.fileDir }}` bezeichnet in der Projektdatei das Projektverzeichnis:

```yaml
schemaVersion: "1"
kits:
  - /Users/DEIN-NAME/.sbx-kits/pi-web-access
```

Prüfe mit `sbx env plan --name <meine-aenderung>`, ob das Kit zusätzlich zu den globalen Kits aufgeführt ist, und erstelle eine neue Sandbox. Das Kit installiert [`pi-web-access`](https://pi.dev/packages/pi-web-access); die freigegebenen Ziele stehen in der Kit-Datei. Exa funktioniert standardmäßig ohne Schlüssel. DuckDuckGo muss ausdrücklich als Anbieter gewählt oder in `searchRouting` konfiguriert werden. Private GitHub-Inhalte benötigen passende Zugangsdaten.

Für die YouTube-Videoanalyse hinterlege zusätzlich einen Gemini-API-Schlüssel auf dem Host und erstelle danach die Sandbox neu:

```bash
sbx secret set-custom --host generativelanguage.googleapis.com --env GEMINI_API_KEY --header x-goog-api-key
```

Gib den Schlüssel nur an der interaktiven Eingabeaufforderung ein. Das Secret gilt standardmäßig für alle lokalen Sandboxes, ist aber an den Gemini-Host gebunden; in der Sandbox steht nur ein Platzhalter. Die Bildextraktion aus YouTube-Videos benötigt zusätzlich `yt-dlp`, `ffmpeg` und möglicherweise weitere Freigaben für Video-Hosts; das Kit installiert diese Werkzeuge nicht.

Die Netzwerkfreigaben gelten für die gesamte Sandbox. Suchanfragen und bei der Videoanalyse auch Video-URLs und Prompts werden an externe Anbieter übertragen; verwende keine vertraulichen Inhalte und beachte mögliche Kosten. Direkte Seitenabrufe anderer Domains, zusätzliche GitHub-Ziele und andere Suchanbieter benötigen gegebenenfalls weitere Netzwerkfreigaben. Auch Exa mit API-Schlüssel verwendet einen anderen als den freigegebenen Endpunkt. Gib weitere Ziele nur bewusst frei. Teste die Suche mit einem öffentlichen, unverfänglichen Begriff.

### Web-Vorschau öffnen

Starte den Dev-Server in der Sandbox so, dass er auf `0.0.0.0` lauscht, etwa mit `npm run dev -- --host 0.0.0.0` bei Vite. Gib den Port bei laufender Sandbox auf dem Host frei:

```bash
sbx port publish <meine-aenderung> 127.0.0.1:5173:5173
```

Öffne `http://127.0.0.1:5173` im Browser. Passe die Portnummer an das Projekt an.

### Apple Silicon

[Docker Sandboxes](https://docs.docker.com/ai/sandboxes/install/) benötigt auf dem Mac Apple Silicon und macOS 14 oder neuer, aber kein Docker Desktop. Das OpenRouter-Modell läuft remote; lokal benötigen vor allem Sandbox, VS Code und Builds oder Tests Ressourcen.

Starte mit den Standardwerten und stoppe bei anhaltend hohem Speicherdruck zunächst ungenutzte Sandboxes. Falls nötig, probiere für eine neue Sandbox mit leichtem Projekt `sandboxOptions.memory: 4g` und `sandboxOptions.cpus: 4` in einer [lokalen Override-Datei](https://docs.docker.com/ai/sandboxes/configuration/environment-files/#combine-team-defaults-and-personal-settings). Achte bei nativen Abhängigkeiten auf `linux/arm64` und installiere Node- und Python-Abhängigkeiten in der Sandbox, statt `node_modules` oder `.venv` vom Mac zu übernehmen.
