#!/bin/bash
set -euo pipefail

PROJECT_DIR="$(cd "$(dirname "$0")" && pwd)"
APP_BUNDLE="$PROJECT_DIR/IntelMac Revive.app"
DIST_DIR="$PROJECT_DIR/dist"
STAGING_DIR="$DIST_DIR/dmg_staging"
DMG_OUT="$DIST_DIR/IntelMac-Revive-1.0.0-Universal.dmg"

if [ ! -d "$APP_BUNDLE" ]; then
    "$PROJECT_DIR/build_app.sh"
fi

rm -rf "$STAGING_DIR" "$DMG_OUT"
mkdir -p "$STAGING_DIR"

cp -R "$APP_BUNDLE" "$STAGING_DIR/"
ln -s /Applications "$STAGING_DIR/Applications"

hdiutil create \
    -volname "IntelMac Revive 1.0.0" \
    -srcfolder "$STAGING_DIR" \
    -ov \
    -format UDZO \
    "$DMG_OUT"

rm -rf "$STAGING_DIR"
echo "✅ DMG Universal creado en: $DMG_OUT"
