# Playnest source

The website at the top of this repo (`index.html`, `sw.js`) is **generated** from this folder. Don't edit it by hand.

| Path | What it is |
|---|---|
| `playnest.html` | The whole app in one file (all games, styles, Supabase calls). **This is the master copy.** |
| `games/draw.js`, `games/chit.js`, `games/chr.js`, `games/movies.js` | Draw Drama and Childhood Classics modules. They are already merged into `playnest.html` and kept here for reference. |
| `tools/buildweb.py <ver>` | Turns `playnest.html` into the website `index.html` + `sw.js` (cache `playnest-v<ver>`). |
| `tools/patches/` | One-time scripts used to add earlier features (history). |
| `tests/` | Browser tests (Playwright + Python). `mock.py` is a fake in-memory Supabase, so tests never touch real data. |
| `android/` | Android app: manifest, icons, Java source `src/app/playnest/MainActivity.java` (WebView, share, Smart View/Cast opener, TV detection, keep-screen-on, full screen) and `build-apk.sh`. `classes.dex` is the last compiled copy. |

## Games
Dumb Charades (Bollywood, 2 teams, one phone, offline) · Together Tales · Fun on Run · Party Sharty · Draw Drama (live) · Childhood Classics: Raja Mantri Chor Sipahi and Alphabet Panic! (Name Place Animal Thing with custom categories, live).
Party Sharty has two timed games, Wrong Answers Only and 5 Second Challenge. Their questions are built in (`RTW`, `RTF`); Admin → Party Sharty can also copy them to the online question list.
Secret Mission (in Party Sharty) needs no server: each private link (`#mission=…`) carries the names, missions and reveal time. Only add new missions at the END of `RTM`, because sent links store positions.
Sar Pe Naam (2 teams, phone on forehead), Dedh Shaana and Filmy Shaana (trivia board races) run offline on one phone. Each lives in its own `<template id="xg-…">` and shadow root at the end of `playnest.html`.
Live games use Supabase Realtime broadcast. Only names and scores are saved, never drawings.

## Publish a change
1. Edit `playnest.html` and run the tests: `cd tests && python3 chit_test.py` (and the others).
2. `python3 tools/buildweb.py <next version>` and copy the generated `index.html` and `sw.js` to the repo root.
3. Commit and push. GitHub Pages updates https://vharsh62-bot.github.io/playnest/.
4. For the APK: bump `versionCode` and `versionName` in `android/AndroidManifest.xml`, then run `android/build-apk.sh`.

## Not in the repo (on purpose)
- **The APK signing key** (`playnest.keystore`) and its password. Keep it safe: without it, phones can't update the app in place.
- Real family test data.
