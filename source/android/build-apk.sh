#!/bin/bash
# Builds Playnest.apk from ../playnest.html.
# Needs Android build-tools (aapt2, zipalign, apksigner) and android.jar (API 34).
# The signing key is NOT in this repo. Set: KEYSTORE=/path/playnest.keystore KS_PASS=...
set -e
cd "$(dirname "$0")"
BT=${BT:-$HOME/sdk/bt/android-15}; JAR=${JAR:-$HOME/sdk/p34/android-34/android.jar}
VC=$(grep -o 'versionCode="[0-9]*"' AndroidManifest.xml | grep -o '[0-9]*'); VN=$(grep -o 'versionName="[^"]*"' AndroidManifest.xml | cut -d'"' -f2)
mkdir -p build assets && cp ../playnest.html assets/index.html
$BT/aapt2 compile --dir res -o build/res.zip
$BT/aapt2 link -I $JAR --manifest AndroidManifest.xml -A assets --version-code $VC --version-name $VN -o build/unsigned.apk build/res.zip
(cd build && cp ../classes.dex . && zip -q -j unsigned.apk classes.dex)
$BT/zipalign -f 4 build/unsigned.apk build/aligned.apk
$BT/apksigner sign --ks "$KEYSTORE" --ks-pass pass:"$KS_PASS" --out build/Playnest.apk build/aligned.apk
echo "Built build/Playnest.apk ($VN, code $VC)"
