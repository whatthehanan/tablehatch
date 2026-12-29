#!/bin/sh
# Builds build/TableHatch.app. Pass --dev for a quicker, unoptimized build.
set -eu
cd "$(dirname "$0")/.."
export PATH="$HOME/.blood/bin:$PATH"
# Blood 0.0.20 links against the Command Line Tools SDK. A newer Xcode SDK fails to link.
export DEVELOPER_DIR=/Library/Developer/CommandLineTools

app=build/TableHatch.app
mkdir -p "$app/Contents/MacOS" "$app/Contents/Resources"
blood build "$@" tablehatch.main -o "$app/Contents/MacOS/tablehatch"
cp assets/tablehatch.icns "$app/Contents/Resources/tablehatch.icns"
cat > "$app/Contents/Info.plist" <<'PLIST'
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0"><dict>
  <key>CFBundleName</key><string>TableHatch</string>
  <key>CFBundleDisplayName</key><string>TableHatch</string>
  <key>CFBundleIdentifier</key><string>local.tablehatch</string>
  <key>CFBundleExecutable</key><string>tablehatch</string>
  <key>CFBundleIconFile</key><string>tablehatch</string>
  <key>CFBundlePackageType</key><string>APPL</string>
  <key>CFBundleShortVersionString</key><string>0.7.0</string>
  <key>CFBundleVersion</key><string>10</string>
  <key>LSMinimumSystemVersion</key><string>15.0</string>
  <key>NSHighResolutionCapable</key><true/>
</dict></plist>
PLIST
codesign --force --sign - "$app"
echo "Built $app"
