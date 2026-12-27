# Bloom Games 🌸

A small game store with 12 garden-themed games.

**Play now:** https://engkhkh.github.io/bloom-games/ The same code runs on the web, Android, iPhone/iPad and Windows.

| Game | Type | Score |
|---|---|---|
| 🎵 Bee Dance | Brain (memory and tune) | Longest dance |
| 🍯 Nectar Sort | Brain (colour sort, endless levels) | Levels cleared |
| 🧱 Bloom Blocks | Puzzle (8×8 block puzzle) | Points |
| 🐹 Mole Patch | Arcade (30 s) | Points |
| 🌺 Four in a Row | Board (vs computer) | Wins |
| 🐍 Garden Snake | Arcade | Flowers eaten |
| 🌼 Petal 2048 | Puzzle | Points |
| 🃏 Flower Pairs | Memory | Fewest moves |
| 🌻 Bee Tac Toe | Board (vs computer) | Wins |
| 🕳️ Mole Sweeper | Logic (9×9, 10 moles) | Fastest time |
| 🐝 Flappy Bee | Arcade | Gaps passed |
| 🌷 Bloom Merge | Puzzle (opens the live site) | – |

English and Arabic (right-to-left), touch + keyboard, sound and vibration, light/dark theme, category filters, 17 trophies, a daily challenge with streaks. Games pause when the app is in the background. The web version works offline. No ads, no accounts, no data collection. Best scores and settings are saved on the device.

## Folders

```
web/          the games (one index.html, no build step), privacy.html, offline files (sw.js, manifest)
android/      Android Studio project (Capacitor)
ios/          Xcode project (Capacitor)
desktop/      Windows app: WPF + WebView2, targets .NET 8 and .NET Framework 4.8
marketing/    store kits: Google Play and App Store listing text (EN/AR), screenshots, feature graphic, icon.
              Remake the screenshots with `python marketing/make_screenshots.py`
assets/       icon and splash sources (run `npm run icons` after changing them)
.github/      CI: builds everything on every push to main
```

## Run it

- **Web:** open `web/index.html` in a browser.
- **Android:** `npm ci && npx cap sync android && npx cap open android`, then Run in Android Studio.
- **iPhone:** on a Mac: `npm ci && npx cap sync ios && npx cap open ios`, then Run in Xcode.
- **Windows:** `dotnet run --project desktop -f net8.0-windows` (or open `desktop/BloomGames.Desktop.csproj` in Visual Studio).
  - F11 = full screen, Esc = back. Remembers its window size. Needs the Edge WebView2 Runtime (already in Windows 10/11).

After changing anything in `web/`, run `npx cap sync` so the phone projects get the new files.

## What CI builds (GitHub Actions → `Build all apps`)

| Job | Output |
|---|---|
| web | Deploys `web/` to GitHub Pages (turn Pages on: Settings → Pages → Source: GitHub Actions) |
| android | `bloom-games-debug.apk`, `bloom-games-play.aab` |
| ios | Simulator build, to check that it compiles |
| windows | `BloomGames-Setup.exe`, `BloomGames-portable.zip` (.NET 8), `BloomGames-netframework48.zip` |

Every push to main updates the GitHub Release for the current version, so the newest files are always at
https://github.com/engkhkh/bloom-games/releases/latest (bloom-games.apk, bloom-games-play.aab, BloomGames-Setup.exe).

## Publish on Google Play

**Easiest:** on your Windows PC, in the Bloom-Games folder, run
`powershell -ExecutionPolicy Bypass -File scripts\setup-play-signing.ps1`.
It reuses your Bloom Merge key (or makes a new one), checks the password, and adds the 4 GitHub secrets for you.
The manual steps are below.

1. Make an upload key once (keep it safe, you can never replace a lost one without Google support):
   `keytool -genkey -v -keystore bloom-games.jks -keyalg RSA -keysize 2048 -validity 10000 -alias bloomgames`
2. In GitHub → Settings → Secrets → Actions, add:
   `ANDROID_KEYSTORE_BASE64` (the output of `base64 -w0 bloom-games.jks`), `ANDROID_KEYSTORE_PASSWORD`, `ANDROID_KEY_ALIAS` (`bloomgames`), `ANDROID_KEY_PASSWORD`.
3. Push to main, download `bloom-games-play.aab` from the run.
4. Play Console → Create app → package name `com.bloomgames.app` → upload the .aab to a testing track.
   Copy the store text from `marketing/google-play-listing.md` and upload the pictures from `marketing/`.
5. Privacy policy URL: `https://<your-user>.github.io/bloom-games/privacy.html`. Data safety: no data collected. Ads: none.
   Content rating: everyone. Use a title that is different from the short description (this caused the Bloom Merge rejection).
6. Personal Google Play developer accounts made after November 2023 must run a closed test with at least 12 testers for 14 days before going to production.

## Publish on the Apple App Store (iPhone/iPad)

You need a Mac with Xcode and an Apple Developer account ($99/year).

1. `npm ci && npx cap sync ios && npx cap open ios`
2. In Xcode: App target → Signing & Capabilities → pick your Team. Bundle ID: `com.bloomgames.app`.
3. Product → Archive → Distribute App → App Store Connect → Upload.
4. In App Store Connect: create the app (copy the text from `marketing/app-store-listing.md`,
   screenshots from `marketing/app-store/`), add screenshots (6.9" and 13" iPad), privacy URL, "Data Not Collected", then submit for review.
   - Apple rejects apps that are only a website in a wrapper (guideline 4.2). Bloom Games is fine because 6 of the 7 games run offline inside the app; keep it that way.

## Publish for Windows

- Share `BloomGames-Setup.exe` from the GitHub Release, or
- Microsoft Store: in Partner Center, choose "EXE or MSI app" and give the Release URL of `BloomGames-Setup.exe`.
- The installer is not code-signed, so Windows SmartScreen will warn ("More info → Run anyway") until you sign it with a code-signing certificate.

## Add a game

1. Write `function mygame(stage, api, signal){ … return { restart(){…}, stop(){…} } }` in `web/index.html`.
   Call `api.score(n)` while playing and `api.over(n)` at the end. Use `signal` for event listeners so they are removed when the player leaves.
2. Add `{id:'mygame', icon:'🎯', bg:'#…', label:'score', make:mygame}` to `GAMES`.
3. Give it a `cat` (`arcade`, `puzzle`, `board`, `brain`) and add `mygame_name` to both `T.en` and `T.ar`.
4. Use `api.sfx('tap'|'flip'|'bad'|'boom'|'flap')` for sounds; scores and game over play their own.
5. Add daily goals for it to `DAILY` and any trophies to `TROPHIES` and unlock them with `api.trophy('id')`.
6. When you release a new web version, bump `CACHE` in `web/sw.js`.
