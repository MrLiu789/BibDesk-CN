#!/bin/bash
set -eu
cd "$(dirname "$0")/.."
clang -fobjc-arc -framework Cocoa scripts/probe.m -Wl,-sectcreate,__TEXT,__info_plist,scripts/probe.plist -o build/probe
for lang in zh-Hans en; do
 build/probe "$PWD/build/BibDesk-CN-Preview.app" "$lang" -AppleLanguages "(\"$lang\",en)"
done
clang -fobjc-arc -framework Cocoa scripts/menu.m -Wl,-sectcreate,__TEXT,__info_plist,scripts/probe.plist -o build/menu
for lang in en zh-Hans; do
 build/menu "$PWD/build/BibDesk-CN-Preview.app" -AppleLanguages "(\"$lang\",en)" > "build/menu-$lang.txt"
done
python3 - <<'PY'
import json,pathlib
t=json.load(open('locale/zh-Hans.json'))
def menu(lang):
 return [s.split('\t') for s in pathlib.Path('build/menu-'+lang+'.txt').read_text().split('\n') if s]
a,b=menu('en'),menu('zh-Hans')
print('menu items',len(a),len(b))
assert len(a)==len(b)>100
for (s,k),(z,l) in zip(a,b):
 assert k==l,(k,l)
 assert t.get(s,s)==z,(s,z)
PY
python3 scripts/widths.py
python3 scripts/check.py
