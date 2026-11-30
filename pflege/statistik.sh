#!/bin/sh
# Hängt die Nutzungszahlen an pflege/statistik.csv an: Release-Downloads je Datei (Summe über alle Releases)
# und GitHub-Traffic (Aufrufe/Klone der letzten 14 Tage). Aufruf aus dem Repo-Hauptordner.
set -e
REPO=sts-ibk/skill_behindertenhilfe_tirol
F=pflege/statistik.csv
[ -f "$F" ] || echo "datum;downloads_zip;downloads_md;downloads_liesmich;aufrufe_14t;besucher_14t;klone_14t;klonende_14t" > "$F"
dl() { gh api "repos/$REPO/releases" --paginate --jq "[.[].assets[] | select(.name==\"$1\") | .download_count] | add // 0"; }
V=$(gh api "repos/$REPO/traffic/views" --jq '"\(.count);\(.uniques)"')
C=$(gh api "repos/$REPO/traffic/clones" --jq '"\(.count);\(.uniques)"')
echo "$(date +%Y-%m-%d);$(dl skill_behindertenhilfe_tirol.zip);$(dl skill_behindertenhilfe_tirol.md);$(dl LIESMICH.md);$V;$C" >> "$F"
tail -1 "$F"
