#!/bin/sh
# Erzeugt die Weitergabedateien in zum_weitergeben/ (aus dem Repo-Hauptordner aufrufen).
# 1) ZIP mit SKILL.md, references/ und quellen/ im Ordner fachsprache-behindertenhilfe-tirol/
# Feste Dateinamen ohne Datum, damit verschickte Links gültig bleiben.
# 2) eine Markdown-Datei mit SKILL.md und allen references/*.md (Quelltexte nur verlinkt)
# 3) LIESMICH.md aus pflege/readme_vorlage.md (Stand = heutiges Datum)
set -e
STAND=$(date +%Y-%m-%d)
NAME=skill_behindertenhilfe_tirol
OUT=zum_weitergeben
TMP=$(mktemp -d)
mkdir -p "$OUT"
rm -f "$OUT"/*.zip "$OUT"/*.md "$OUT"/stand.txt
mkdir -p "$TMP/fachsprache-behindertenhilfe-tirol"
cp -r SKILL.md references quellen "$TMP/fachsprache-behindertenhilfe-tirol/"
# Prüfwort 2 gehört nur zum Start per Link (start.md), nicht in die Weitergabedateien
sed -i "/^Prüfwort 2: /d" "$TMP/fachsprache-behindertenhilfe-tirol/references/glossar.md"
(cd "$TMP" && zip -qr -X "$OLDPWD/$OUT/${NAME}.zip" fachsprache-behindertenhilfe-tirol)
MD="$OUT/${NAME}.md"
{
  cat SKILL.md
  printf '\n\n---\n\n> **Hinweis zu dieser Gesamtdatei:** Alle Referenzdateien folgen unten als eigene Abschnitte. Verweise wie `references/glossar.md` meinen den Abschnitt mit diesem Dateinamen. Die Quelltexte (Gesetz, Verordnungen, Richtlinien, Pläne) sind in `references/quellen.md` verlinkt.\n'
  for f in references/*.md; do
    printf '\n\n---\n\n'
    sed -e '/^Prüfwort 2: /d' -e 's/^#/##/' -e "1s|\$| (\`$f\`)|" "$f"
  done
} > "$MD"
rm -rf "$TMP"
sed "s/{{STAND}}/$(date +%d.%m.%Y)/" pflege/readme_vorlage.md > "$OUT/LIESMICH.md"
# 4) stand.txt für die Aktualitätsprüfung im Skill: „Version · Stand“ aus SKILL.md
sed -n 's/^\*\*Version: \(.*\) · Stand: \([0-9.]*\)\.\*\*.*/\1 · \2/p' SKILL.md | head -1 > "$OUT/stand.txt"
test -s "$OUT/stand.txt" || { echo "Stand-Zeile in SKILL.md nicht gefunden" >&2; exit 1; }
ls -la "$OUT"
