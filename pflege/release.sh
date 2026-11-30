#!/bin/sh
# Veröffentlicht den aktuellen Stand als GitHub-Release (Downloads werden je Datei gezählt).
# Vorher: pflege/build_weitergabe.sh, Commit und Push. Aufruf aus dem Repo-Hauptordner.
set -e
REPO=sts-ibk/skill_behindertenhilfe_tirol
STAND=$(cat zum_weitergeben/stand.txt)              # z. B. „Beta · 30.11.2026“
DATUM=$(echo "$STAND" | sed 's/.* · //')            # 30.11.2026
TAG=$(echo "$STAND" | sed 's/ · .*//' | tr 'A-Z' 'a-z')-$(echo "$DATUM" | awk -F. '{print $3"-"$2"-"$1}')
gh release view "$TAG" -R "$REPO" >/dev/null 2>&1 && { echo "Release $TAG gibt es schon – Assets werden ersetzt"; \
  gh release upload "$TAG" -R "$REPO" --clobber zum_weitergeben/skill_behindertenhilfe_tirol.zip zum_weitergeben/skill_behindertenhilfe_tirol.md zum_weitergeben/LIESMICH.md; exit 0; }
gh release create "$TAG" -R "$REPO" --target main --latest \
  --title "Skill Fachsprache Behindertenhilfe Tirol – $STAND" \
  --notes "Stand $DATUM. Download: ZIP für Claude (als Skill hochladen), Markdown-Datei für andere KIs, LIESMICH mit Kurzinfo." \
  zum_weitergeben/skill_behindertenhilfe_tirol.zip zum_weitergeben/skill_behindertenhilfe_tirol.md zum_weitergeben/LIESMICH.md
