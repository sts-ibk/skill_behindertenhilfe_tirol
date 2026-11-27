#!/bin/sh
# Erzeugt die Weitergabedateien in zum_weitergeben/ (aus dem Repo-Hauptordner aufrufen).
# 1) ZIP mit SKILL.md, references/ und quellen/ im Ordner fachsprache-behindertenhilfe-tirol/
# 2) eine Markdown-Datei mit SKILL.md und allen references/*.md (Quelltexte nur verlinkt)
set -e
STAND=$(date +%Y-%m-%d)
NAME=skill_behindertenhilfe_tirol
OUT=zum_weitergeben
TMP=$(mktemp -d)
rm -f "$OUT"/*.zip "$OUT"/*.md
mkdir -p "$TMP/fachsprache-behindertenhilfe-tirol"
cp -r SKILL.md references quellen "$TMP/fachsprache-behindertenhilfe-tirol/"
(cd "$TMP" && zip -qr -X "$OLDPWD/$OUT/${NAME}_${STAND}.zip" fachsprache-behindertenhilfe-tirol)
MD="$OUT/${NAME}_${STAND}.md"
{
  cat SKILL.md
  printf '\n\n---\n\n> **Hinweis zu dieser Gesamtdatei:** Alle Referenzdateien folgen unten als eigene Abschnitte. Verweise wie `references/glossar.md` meinen den Abschnitt mit diesem Dateinamen. Die Quelltexte (Gesetz, Verordnungen, Richtlinien, Pläne) sind in `references/quellen.md` verlinkt.\n'
  for f in references/*.md; do
    printf '\n\n---\n\n'
    sed -e 's/^#/##/' -e "1s|\$| (\`$f\`)|" "$f"
  done
} > "$MD"
rm -rf "$TMP"
ls -la "$OUT"
