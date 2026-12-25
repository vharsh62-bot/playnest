#!/bin/bash
# Builds Playnest.apk from ../playnest.html and src/ (Java WebView wrapper).
# Needs Android build-tools 35 (aapt2, d8, zipalign, apksigner), android.jar (API 34) and a JDK.
# The signing key is NOT in this repo. Set: KEYSTORE=/path/playnest.keystore KS_PASS=...
set -e
cd "$(dirname "$0")"
BT=${BT:-$HOME/sdk/bt/android-15}; JAR=${JAR:-$HOME/sdk/p34/android-34/android.jar}
VC=$(grep -o 'versionCode="[0-9]*"' AndroidManifest.xml | grep -o '[0-9]*'); VN=$(grep -o 'versionName="[^"]*"' AndroidManifest.xml | cut -d'"' -f2)
rm -rf build && mkdir -p build/gen build/cls build/dex assets && cp ../playnest.html assets/index.html
$BT/aapt2 compile --dir res -o build/res.zip
$BT/aapt2 link -I $JAR --manifest AndroidManifest.xml -A assets --java build/gen --version-code $VC --version-name $VN -o build/unsigned.apk build/res.zip
javac -source 8 -target 8 -bootclasspath $JAR -cp $JAR -d build/cls build/gen/app/playnest/R.java src/app/playnest/MainActivity.java
$BT/d8 --min-api 24 --lib $JAR --output build/dex $(find build/cls -name '*.class')
(cd build && cp dex/classes.dex . && zip -q -j unsigned.apk classes.dex)
$BT/zipalign -f 4 build/unsigned.apk build/aligned.apk
$BT/apksigner sign --ks "$KEYSTORE" --ks-pass pass:"$KS_PASS" --out build/Playnest.apk build/aligned.apk
echo "Built build/Playnest.apk ($VN, code $VC)"
