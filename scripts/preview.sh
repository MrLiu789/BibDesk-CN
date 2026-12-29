#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")/.."
mkdir -p build
app=/Applications/BibDesk.app
dst="build/BibDesk-CN-Preview.app"
[ ! -e "$dst" ] || { echo "Output already exists. Move it before rebuilding."; exit 1; }
[ "$(plutil -extract CFBundleVersion raw "$app/Contents/Info.plist")" = 6124 ]
codesign --verify --deep --strict "$app"
ditto "$app" "$dst"
lang=resources/zh-Hans.lproj
if [ -d work/bibdesk/zh-Hans.lproj ]; then lang=work/bibdesk/zh-Hans.lproj; fi
ditto "$lang" "$dst/Contents/Resources/zh-Hans.lproj"
plutil -replace SUEnableAutomaticChecks -bool NO "$dst/Contents/Info.plist"
codesign --force --sign - "$dst"
codesign --verify --deep --strict "$dst"
codesign --verify --deep --strict "$app"
