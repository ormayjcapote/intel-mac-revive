#!/bin/bash
set -euo pipefail

PROJECT_DIR="$(cd "$(dirname "$0")" && pwd)"
APP_BUNDLE="$PROJECT_DIR/IntelMac Revive.app"
ARCH_BUILD_DIR="$PROJECT_DIR/.build_arch"
MACOS_DIR="$APP_BUNDLE/Contents/MacOS"
RESOURCES_DIR="$APP_BUNDLE/Contents/Resources"
SDK_PATH="$(xcrun --sdk macosx --show-sdk-path)"

rm -rf "$ARCH_BUILD_DIR"
mkdir -p "$MACOS_DIR" "$RESOURCES_DIR" "$ARCH_BUILD_DIR"

for ARCH in x86_64 arm64; do
    TARGET="${ARCH}-apple-macos12.0"
    echo "==> Compilando IntelMacRevive para $TARGET..."
    swiftc -O \
        -sdk "$SDK_PATH" \
        -target "$TARGET" \
        -framework Cocoa \
        -framework WebKit \
        "$PROJECT_DIR/native/main.swift" \
        -o "$ARCH_BUILD_DIR/IntelMacRevive_${ARCH}"
done

echo "==> Combinando binario Universal (x86_64 + arm64) con lipo..."
lipo -create \
    "$ARCH_BUILD_DIR/IntelMacRevive_x86_64" \
    "$ARCH_BUILD_DIR/IntelMacRevive_arm64" \
    -output "$MACOS_DIR/IntelMacRevive"
rm -rf "$ARCH_BUILD_DIR"
chmod +x "$MACOS_DIR/IntelMacRevive"

# Sync server.py & static files inside Resources
cp "$PROJECT_DIR/server.py" "$RESOURCES_DIR/server.py"
chmod +x "$RESOURCES_DIR/server.py"
rm -rf "$RESOURCES_DIR/static"
cp -R "$PROJECT_DIR/static" "$RESOURCES_DIR/static"

cat > "$APP_BUNDLE/Contents/Info.plist" << 'EOF'
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
  <key>CFBundleName</key>
  <string>IntelMac Revive</string>
  <key>CFBundleDisplayName</key>
  <string>IntelMac Revive</string>
  <key>CFBundleIdentifier</key>
  <string>com.intelmacrevive.app</string>
  <key>CFBundleVersion</key>
  <string>1.0.0</string>
  <key>CFBundleShortVersionString</key>
  <string>1.0.0</string>
  <key>CFBundleExecutable</key>
  <string>IntelMacRevive</string>
  <key>CFBundleIconFile</key>
  <string>AppIcon</string>
  <key>CFBundlePackageType</key>
  <string>APPL</string>
  <key>LSArchitecturePriority</key>
  <array>
    <string>arm64</string>
    <string>x86_64</string>
  </array>
  <key>LSMinimumSystemVersion</key>
  <string>12.0</string>
  <key>NSHighResolutionCapable</key>
  <true/>
</dict>
</plist>
EOF

echo "==> Firmando paquete (ad-hoc)..."
codesign --force --deep --sign - "$APP_BUNDLE"
lipo -info "$MACOS_DIR/IntelMacRevive"
echo "✅ IntelMac Revive.app Universal listo en: $APP_BUNDLE"
