#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")/.."
name=BibDesk-CN-1.9.14-preview.1
mkdir -p build dist
tmp=$(mktemp -d "$PWD/build/package.XXXXXX")
mkdir "$tmp/$name"
git archive HEAD | tar -xf - -C "$tmp/$name"
(cd "$tmp/$name" && bash scripts/preview.sh)
app=BibDesk-CN-Preview.app
mv "$tmp/$name/build/$app" "$tmp/"
rmdir "$tmp/$name/build"
ditto -c -k --norsrc --keepParent "$tmp/$name" "dist/$name-resources.zip"
mkdir "$tmp/macOS"
mv "$tmp/$app" "$tmp/macOS/"
cp "$tmp/$name/"{README.md,NOTICE.md,BibDesk-CREDITS.txt} "$tmp/macOS/"
ditto -c -k --norsrc --keepParent "$tmp/macOS" "dist/$name-macOS-universal.zip"
ditto -x -k "dist/$name-macOS-universal.zip" "$tmp/unpacked"
codesign --verify --deep --strict "$tmp/unpacked/macOS/$app"
diff -qr "$tmp/unpacked/macOS/$app/Contents/Resources/zh-Hans.lproj" "$tmp/$name/resources/zh-Hans.lproj"
(cd dist && shasum -a 256 "$name-macOS-universal.zip" "$name-resources.zip" > SHA256SUMS && shasum -a 256 -c SHA256SUMS)
