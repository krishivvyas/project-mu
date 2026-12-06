<div align="center">

# 無 &nbsp;Project Mu

**A zero-trace Chromium, built by automation instead of a fork.**

*The session exists vividly while you use it, then returns to nothing.*

</div>

> [!NOTE]
> **Status: early.** Mu builds in CI into a Windows release (setup wizard and
> portable zip) and Android APKs for arm64, 32-bit ARM and x86_64 on Chromium
> 159.0.8154.59 (latest release `mu-159.0.8154.59-r27`; the first Android APK
> shipped in `r18`, the first x86_64 APK in `r27`). See
> [What Mu changes today](#what-mu-changes-today) for exactly what is and isn't
> covered.

---

## The philosophy

In Zen aesthetics, **Mu (無)** is the fertile void: nothingness, non-attachment,
the state before form. Project Mu treats privacy as that aesthetic rather than
as a security checklist.

| Principle | In the browser |
|---|---|
| **Mu 無**: the ephemeral void | A conventional browser hoards history, cookies, search queries and cache. Mu is built around non-attachment. A session lives in memory and is gone when the window closes. |
| **Ma 間**: negative space | No news feeds, weather widgets, shopping tiles or sync badges. The chrome steps back so the page can breathe. |
| **Ichi-go ichi-e 一期一会**: one time, one meeting | Every session is a single, unrepeatable encounter. Closing the window doesn't "clear data". The session dissolves. |
| **Shibui 渋い**: quiet restraint | Not the purple incognito theme, and not a neon gamer dark mode. Sumi ink and washi paper (see [Design system](#design-system)). |

### What Mu changes today

Each patch changes a **default**, so every setting can still be changed in
Settings. Most are the same settings an enterprise policy controls, which
upstream Chromium already tests.

| Patch | Effect |
|---|---|
| `0001` default search | DuckDuckGo is the default search engine in every region. The New Tab page stays local, so opening a tab makes no request to the search engine. |
| `0002` no history | Page visits are not written to the History database (the `SavingBrowserHistoryDisabled` mechanism). |
| `0003` Google services off | No browser sign-in prompts, no Google Translate offers, no preloading or prefetching, and metrics reporting off regardless of installer consent. |
| `0004` session returns to Mu | Cookies and site data are session-only and deleted on exit. Keep a site signed in under *Settings → Privacy → Site settings*. History, the downloads list and the cache are also deleted when the browser closes, or on the next start after a crash. |
| `0005` hardened defaults | Third-party cookies blocked in every window. Do Not Track sent. WebRTC cannot reveal your local (LAN) IP addresses. *Always use secure connections* (HTTPS-Only) on. No `<a ping>` click-tracking beacons. The address bar no longer sends what you type to the search engine for suggestions. Mu stops running when its last window closes instead of staying in the background, so clear-on-exit really runs. |
| `0006` own profile (Windows) | Mu keeps its profile in `%LOCALAPPDATA%\Project Mu\User Data` instead of sharing `%LOCALAPPDATA%\Chromium` with any other Chromium on the machine. |
| `0007` Mu's look on every start | The Sumi theme and Mu's New Tab page (unpacked extensions in `mu\` next to `mu.exe`) load however Mu is started, plus uBlock Origin Lite when it was chosen in the installer. |
| `0008`–`0009` quiet start | No "Google API keys are missing" bar and no Chromium welcome screen. |
| `0010` Mu's interface | No blue accents (every accent maps to Mu's greys), no profile button in normal windows, no toolbar icons for Mu's built-in extensions. |
| `0011` no registry extensions | Programs on the PC (antivirus "web advisors", toolbars, adware) cannot slip an extension into Mu through the Windows registry; enterprise policy still works. No footer bar under the New Tab page. |
| `0012` quiet address bar | The focused address bar gets a soft grey ring instead of a heavy white outline; other controls keep the high-contrast keyboard focus ring. |
| `0013` rail mark | The active tab in the side rail carries Mu's red inkan mark; Mu's own theme no longer shows an "Installed theme… Undo" bar. The rail's "Tab groups" button starts unpinned (initial preferences). |
| `0014` no sync promo, no colour | History never shows the "sync your history" promo; the secondary and tertiary palettes go grey too, so the inkan red is the only colour in Mu's UI. |
| `0015` Incognito links | The Incognito and Guest pages' links are washi and underlined instead of Google blue. |
| `0016` no dead menu items | The app menu's Translate item only appears once translation is turned back on (Mu turns it off). |
| `0017` Kage | Mu's private window. Incognito is called **Kage** (影, shadow) throughout the interface; Kage windows are sumi-dark with their own mark (an inkan ensō around 影), and uBlock Origin Lite runs in them too. |
| `0018` mu.exe | The browser ships as `mu.exe`. Chromium finds and checks its own executable by name (the renderer code-signing mitigation, Task Manager's sampling, notifications, web-app shortcuts, start at login), so those use Mu's name. |
| `0019` quiet toolbar | Forward appears only after going back, the menu button is an ensō instead of three dots, there is no divider before it, and the address rests in the middle of the bar (it moves left while you edit). |
| `0020` no Gemini | Gemini in Chrome (glic) is off: no AI assistant button, panel or background extension. `args.gn` also turns off Chromium's experimental field trials, so features like contextual tasks and AI Mode stay off. |
| `0021` Mu on Android | Sumi colours, Mu's name, Mu's New Tab page with the inkan seal (held, it fills with ink and stamps the page), a new session on every start, the ensō menu button, no first-run screens. |
| `0022` Kage on Android | The Kage New Tab page shows Mu's mark (an inkan ensō around 影) with a serif heading, washi text and a kiri cookie card with an inkan edge; Chromium's hat-and-glasses icon becomes the Kage ring everywhere (menus, tab switcher, notifications, address bar, launcher shortcut). |

The product name and logos are not patches: `build.py gen` copies the files in
`branding/src/` (icons, logos, `BRANDING`) over the checkout and renames
"Chromium" to "Project Mu" in the English interface strings (browser, Settings,
Incognito page, site info, security warnings, autofill and password dialogs), which keeps working
when upstream edits those strings.

**uBlock Origin Lite** is offered on the installer's Extensions page (ticked by
default). Classic uBlock Origin is Manifest V2, which current Chromium no longer
runs; uBO Lite is its Manifest V3 edition by the same author. Mu ships the
pinned, checksum-verified release unmodified (GPLv3) and updates it with each
Mu release.

Kept on purpose: saved passwords, autofill entries and site permissions, because
you save those deliberately. Clearing on exit only runs while browser sign-in is
off (the default), so data synced to an account is never wiped.

Safe Browsing is left at Chromium's default because it protects against
phishing and malware. Note that Safe Browsing needs Google API keys, and Mu
ships without them.

**On Android** the patches apply, but not all of them have the same effect.
Android apps don't really "exit", so the clear-on-exit list from `0004` does
not run. Session-only cookies last until Android stops the app. The Translate
default from `0003` and background mode from `0005` are desktop settings. DuckDuckGo search, history off,
sign-in off, metrics off and preloading off apply on both platforms. There is
no iOS build: outside the EU, Apple only allows WebKit browsers on iOS, so a
Chromium-based Mu can't be shipped there.

### What Mu is not

Mu stops your **own machine** from remembering you. It is not an anonymity tool:
it does not hide your IP address, and the sites you visit still see your
traffic. If you need anonymity, use [Tor Browser](https://www.torproject.org/).

---

## Why patches, not a fork

Chromium is a 100 GB+ repository that changes every day. A solo developer who
forks it inherits a permanent merge war. Mu keeps **no copy of Chromium at all**.
The repository holds only a few small `.patch` files and the automation that
applies them to a fresh upstream release.

| | Traditional fork | Project Mu |
|---|---|---|
| Repository size | 100 GB+ of Chromium history | A few hundred KB |
| Tracking upstream | Rebase or merge thousands of commits | Weekly CI picks up the newest Stable tag automatically |
| What you maintain | Everything | Only the lines you changed |
| When upstream breaks a change | Merge conflicts across the tree | The patch engine halts and shows the exact hunk that no longer fits |
| Build machine | Your own 32-core workstation | GitHub's free runners |

### The pipeline

```mermaid
flowchart LR
    A["Chromium Dash<br/>latest Stable"]
    B["gclient sync<br/>shallow, at release tag"]
    C["apply_patches.py<br/>patches/*.patch"]
    D["gn gen<br/>args.gn"]
    E["ninja, stage 1<br/>about 5 h"]
    F["ninja, stages 2 to 8<br/>resume from artifact"]
    G["package<br/>setup.exe, portable .zip, .apk"]
    H["GitHub Release<br/>mu-version-rN"]
    A --> B
    B --> C
    C --> D
    D --> E
    E -- unfinished, pack state --> F
    E -- finished --> G
    F -- finished --> G
    G --> H
```

Building Chromium takes roughly 12 to 20 hours on GitHub's free 4-core Windows
runners, and a single job may run for at most 6. Mu splits the build into
chained **stages**. Each stage compiles until a time budget runs out, then
stops ninja cleanly and packs the half-built tree with 7-Zip, keeping file
timestamps exact so ninja can resume. The next stage restores it and carries on.
The first stage to finish packages the browser, and a final job publishes it.

---

## Repository layout

```text
project-mu/
├── .github/workflows/
│   ├── build-chromium.yml   # orchestrator: resolve version, Windows + Android stage chains, release
│   ├── build-stage.yml      # one ~6 h Windows stage: sync/restore, compile, package or hand off
│   └── build-stage-android.yml  # the same for Android, on Linux
├── patches/
│   ├── 0001-default-search-duckduckgo.patch
│   ├── 0002-disable-history-by-default.patch
│   ├── 0003-strip-google-telemetry.patch
│   ├── 0004-clear-session-on-exit.patch
│   ├── 0005-harden-privacy-defaults.patch
│   ├── 0006-windows-own-profile-folder.patch
│   ├── 0007 … 0011          # Mu's look, quiet start, interface, no registry extensions
│   └── patch_order.list     # which .patch files apply, in order
├── branding/
│   ├── src/                 # Mu's icons, logos and BRANDING, copied over the checkout by gen
│   └── make_branding.py     # regenerates branding/src from the Mu art
├── installer/
│   ├── project-mu.iss       # Inno Setup wizard for the Windows installer
│   ├── mu-theme/, mu-newtab/  # the Sumi theme and the New Tab page (unpacked extensions)
│   └── make_art.py          # wizard images and icons
├── scripts/
│   ├── fetch_upstream.py    # resolve the latest version; download the source tarball
│   ├── apply_patches.py     # sync src/ to the patch list; diagnose failures
│   ├── build.py             # build driver (sync, doctor, gen, compile, package, sign)
│   └── publish_release.sh   # CI: add one platform's files to the GitHub release
├── args.gn                  # GN build flags, Windows
├── args.android.gn          # GN build flags, Android
├── context.md               # brief for the download website
├── LICENSE                  # MIT
└── README.md
```

---

## Download a release

Every release on the **Releases** page carries these files, each with a
matching `.sha256`. The names never change between versions, so
`https://github.com/krishivvyas/project-mu/releases/latest/download/<file>`
always points at the newest build. Releases up to `r6` used the single name
`project-mu-release.zip`.

| File | Platform |
|---|---|
| `project-mu-windows-x64-setup.exe` | Windows 10/11 x64. Setup wizard; installs for the current user, no admin needed |
| `project-mu-windows-x64-portable.zip` | Windows 10/11 x64. Unzip and run `project-mu-<version>\mu.exe` |
| `project-mu-android-arm64.apk` | Android 10+, 64-bit ARM phones. Only present once Android signing is set up |
| `project-mu-android-arm32.apk` | Android 10+, 32-bit ARM: older and Android Go phones that can't run the arm64 APK. Only present once Android signing is set up |
| `project-mu-android-x86_64.apk` | Android 10+, x86_64: the Android Studio emulator on x86 PCs (which can't run the arm64 APK's web pages under ARM translation) and x86 Chromebooks. Only present once Android signing is set up |

Check a download in PowerShell (the two hashes must match):

```powershell
(Get-FileHash .\project-mu-windows-x64-setup.exe -Algorithm SHA256).Hash.ToLower()
Get-Content .\project-mu-windows-x64-setup.exe.sha256
```

The Windows binaries are not code-signed, so SmartScreen warns on first launch
(*More info → Run anyway*).

The installer is a step-by-step setup wizard: **Welcome → License → Setup type
→ Install folder → Privacy → Shortcuts → Ready → Installing → Finish**. With
*Standard* it skips straight to Ready and uses Mu's defaults. With *Custom* you
choose the folder, the privacy settings (delete cookies on close, block
third-party cookies, HTTPS-Only, Do Not Track, save history, search
suggestions) and the shortcuts. The privacy choices are written to
`initial_preferences` next to `mu.exe` and apply when a new profile is
created. By default it installs for the current user to
`%LOCALAPPDATA%\Programs\Project Mu`, with Start-menu and desktop shortcuts
named **Project Mu**, and registers Mu as a browser. The Finish page can launch
Mu and open *Windows Settings → Default apps* with Mu selected. It is listed in *Installed apps*
as Project Mu, and uninstalling offers to delete the profile too. The browser's
own window title and About page still say "Chromium" until Mu has its own
branding.

Mu's look ships next to `mu.exe` in `mu\`: `mu\theme` is the **Sumi**
theme (sumi `#090A0C` frame and tabs, washi `#E2E8F0` text) and `mu\newtab` is
the New Tab page: negative space, an ensō and 無, and a DuckDuckGo search box
that sends nothing until you press Enter. Tabs live in a slim **side rail**
(Chromium's vertical tabs, collapsed, expanding on hover) instead of the
top strip; the installer's *Tabs* page can switch back to classic tabs. Patch `0007` loads both on every start; the installer's shortcuts
and the portable `Project Mu.cmd` also pass them with `--load-extension`, which
covers builds made before `0007`. Patch `0008` removes Chromium's "Google API
keys are missing" bar. The sources are `installer/mu-theme` and
`installer/mu-newtab`.

**Return to Mu.** A small inkan seal (無) sits in the New Tab page's corner.
Hold it for about a second and it fills with seal red, stamps the page, and the
ink dissolves: every tab and window closes, and the session's cookies, site
data, cache, history (closed tabs included, so Ctrl+Shift+T brings nothing back) and
download list are cleared. One fresh New Tab page is left, reading "Returned to
nothing." Saved passwords stay, and Kage windows are not touched. A short press
only shows the hint, so it never happens by accident; Space or Enter held on
the seal works too. It is all in the New Tab extension, with no rebuild needed.

The rest of the look is also applied at packaging time, with no Chromium rebuild:
`build.py package` renames `chrome.exe` to `mu.exe` (patch `0018` teaches
Chromium the new name), swaps its icons for the Mu seal
(`installer/mu.ico`, and `mu-incognito.ico` for Incognito), and ships an
`initial_preferences` file that gives every new profile the Sumi theme
(Chromium's dark, grayscale colour scheme) and Mu's privacy settings. The
artwork comes from `installer/make_art.py`.

Builds up to `r11` shipped Chromium's bare `mini_installer`, which shows no
window at all and installs as **Chromium**. If you installed one of those,
remove it under *Settings → Apps → Installed apps → Chromium*. Check first that
it's the one in `%LOCALAPPDATA%\Chromium` and not a separate Chromium you use.

On Android, allow your browser or file manager to *install unknown apps*,
then open the APK. Almost every phone from the last several years wants
`project-mu-android-arm64.apk`. Recent flagships (Snapdragon 8 Elite, for
example) can't run 32-bit apps at all, so use `arm32` only if the arm64 APK
says *App not installed*. Every release is signed with the same key, so a newer
APK installs over an older one as an update. On Samsung phones, One UI's
*Auto Blocker* (*Settings → Security and privacy → Auto Blocker*) blocks
APKs from outside the Play and Galaxy stores; turn it off to install, then
back on.

**Testing in the Android Studio emulator.** Use
`project-mu-android-x86_64.apk`. Google's x86_64 system images can run the
arm64 APK by translating ARM code (`libndk_translation`), but Chromium's
renderer crashes under that translation ("Aw, Snap!" on every page, with
`berberis_HandleNoExec` in the crash log). Unmodified upstream Chromium crashes
the same way, so this is the emulator's limit, not a Mu bug. The x86_64 APK
runs natively and loads pages normally:

```powershell
adb install project-mu-android-x86_64.apk
```

If the emulator already has the arm64 build, run
`adb uninstall io.github.krishivvyas.mu` first for a clean start.

---

## Build it yourself (Windows)

### Requirements

- Windows 10/11 x64, **16 GB RAM** or more, about **100 GB free** on an NTFS drive
  that is **not** synced by OneDrive (the scripts refuse to run inside OneDrive)
- **Visual Studio 2026** (or 2022) with *Desktop development with C++* and *C++ ATL/MFC*
- **Windows SDK 10.0.28000** with *Debugging Tools for Windows*.
  `build.py doctor --install-sdk` installs it for you (needs an admin shell)
- Python 3.9 or newer, and Git
- [Inno Setup](https://jrsoftware.org/isinfo.php) 6 or 7, only to build the
  installer (`winget install JRSoftware.InnoSetup`)

### Steps

Run these in PowerShell from the repository root:

```powershell
# 1. Choose a build folder outside OneDrive and get depot_tools
$env:MU_WORKDIR = "C:\mu-build"
git clone https://chromium.googlesource.com/chromium/tools/depot_tools.git C:\mu-build\depot_tools
$env:PATH = "C:\mu-build\depot_tools;$env:PATH"
$env:DEPOT_TOOLS_WIN_TOOLCHAIN = "0"

# 2. Check out the latest Stable Chromium (shallow; can take an hour or more) and apply the Mu patches
$v = python scripts\fetch_upstream.py --print-version
python scripts\build.py sync --version $v
python scripts\apply_patches.py

# 3. Check the toolchain; installs the Windows SDK if needed (admin shell)
python scripts\build.py doctor --install-sdk

# 4. Generate, compile and package
python scripts\build.py gen
python scripts\build.py compile chrome
python scripts\build.py package --version $v --installer-output project-mu-windows-x64-setup.exe
```

The browser runs straight from `C:\mu-build\src\out\Default\chrome.exe`, and
`package` writes `project-mu-windows-x64-portable.zip` (and, with
`--installer-output`, the installer) to the repository root. A full build
takes several hours even on a fast machine. If it stops partway, run `compile`
again and ninja continues where it left off.

### Script reference

| Command | What it does |
|---|---|
| `fetch_upstream.py --print-version` | Print the latest Stable version from Chromium Dash |
| `fetch_upstream.py --workdir D:\mu` | Download the 4+ GB source tarball (resumable, SHA-256 verified) and unpack it to `src/`. Useful for writing patches without a full checkout |
| `apply_patches.py [--status \| --revert]` | Bring `src/` in line with `patch_order.list`: apply new patches, re-apply edited ones, revert removed ones |
| `build.py sync --version V [--target-os android]` | Shallow `gclient` checkout of tag `V`, including every Windows (or Android) toolchain dependency |
| `build.py doctor [--install-sdk]` | Check VS, Windows SDK, Debuggers, depot_tools, ninja and free disk (on Linux: depot_tools, ninja, Android SDK, disk) |
| `build.py gen [--args FILE] [--set KEY=VALUE]` | Copy `args.gn` (or `args.android.gn`) to `out/Default` and run `gn gen`. `--set` replaces one arg from the file, e.g. `--set 'target_cpu="arm"'` for the 32-bit Android build |
| `build.py compile [targets] [--deadline T \| --budget-minutes M]` | Run ninja, stopping cleanly when time runs out (used by CI) |
| `build.py package --version V [--installer-output F]` | Zip Chromium's official Windows file set into `project-mu-windows-x64-portable.zip`; optionally build the setup wizard from the same files with Inno Setup (`installer/project-mu.iss`; set `MU_ISCC` if `ISCC.exe` isn't found) |
| `build.py package-android [--output F]` | Sign `ChromePublic.apk` with the release key into `project-mu-android-arm64.apk` (or `F`) |
| `build.py pack-state` / `unpack-state` | Carry a half-built tree between CI stages (7-Zip on Windows, tar + zstd on Linux) |

Every script accepts `--help`.

---

## Working with patches

A patch is an ordinary `git diff` of the Chromium tree. After `build.py sync`,
`src/` is a git checkout, so:

```powershell
# edit files under C:\mu-build\src, then write the diff straight to a file
git -C C:\mu-build\src diff --output="$PWD\patches\0004-my-change.patch" -- path/to/file.cc
```

Use `--output` rather than `>` redirection. Windows PowerShell can re-encode
redirected output (UTF-16, or a byte-order mark), and the patch tools cannot
read that. Then add the file
name to `patches/patch_order.list` and run `python scripts\apply_patches.py`.

**When upstream moves.** If a new Chromium release changes code a patch
touches, `apply_patches.py` stops at that patch and prints the file and line,
the hunk the patch expected, and the code that is there now. Rebase the patch
by hand against the new source and rerun. Patches already applied are recorded
in `src/.mu/`, so reruns never apply anything twice.

---

## Continuous integration

- **Triggers:** every Monday at 02:23 UTC, or manually from *Actions → Build
  Chromium → Run workflow*, optionally pinning a version.
- **Skip rule:** a scheduled run does nothing if a release for the current
  Stable version already exists. Manual runs always build.
- **Runner:** `windows-2025-vs2026`. Each stage installs Windows SDK 10.0.28000
  if it is missing. Stage 1 builds on the drive with the most free space, and
  later stages reuse the same path so ninja's recorded paths stay valid.
- **Stages:** stage 1 syncs, patches and generates. Every stage compiles for
  about 290 minutes, then either packages the browser or uploads its state as a
  one-day artifact for the next stage. Eight stages are defined. To allow more,
  copy the last stage block in `build-chromium.yml`, bump its number, move
  `last: true` to it, and add it to the release job's `needs`.
- **Android:** three more chains of eight stages run in parallel on
  `ubuntu-24.04`, each building `chrome_public_apk` from `args.android.gn`: one
  for arm64, one for 32-bit ARM (`--set 'target_cpu="arm"'`) and one for x86_64
  (`--set 'target_cpu="x64"'`). Each stage joins the runner's `/` and `/mnt`
  disks into one volume at `/mu`, because a checkout plus build needs about
  100 GB. The chains only run when the signing secrets
  below are set. Otherwise the run warns and releases Windows only.
- **Release:** tagged `mu-<chromium-version>-r<run-number>`. Each platform
  and Android CPU publishes its own files as soon as it finishes, so one failed
  build never holds back the others.

### Android release signing (one-time setup)

Android only installs an update over an app if both are signed with the same
key, so the key is the app's identity. Mu never publishes an APK signed with
Chromium's public debug key, because anyone holding that key could ship a
fake "update". Create your own key once, keep it safe offline, and never
commit it:

```powershell
keytool -genkeypair -v -keystore mu-release.keystore -storetype PKCS12 -alias mu -keyalg RSA -keysize 4096 -validity 10000
[Convert]::ToBase64String([IO.File]::ReadAllBytes("$PWD\mu-release.keystore")) | Set-Clipboard
```

Then add four repository secrets under *Settings → Secrets and variables →
Actions*: `MU_ANDROID_KEYSTORE_B64` (the clipboard), `MU_ANDROID_KEY_ALIAS`
(`mu`), `MU_ANDROID_KEYSTORE_PASSWORD` and `MU_ANDROID_KEY_PASSWORD`. A PKCS12
keystore uses one password for the store and the key, so both password
secrets get the same value. If you lose
the key, existing installs can't be updated. Users would have to uninstall and
reinstall.

The package name `io.github.krishivvyas.mu` in `args.android.gn` is
permanent in the same way. It shipped in the first Android release
(`mu-159.0.8154.34-r18`), so changing it now would make Mu a separate app
that can't update existing installs.

The repository should be **public**. Public repos get free 4-core / 16 GB
Windows runners. Private repos get 2-core / 8 GB runners on metered minutes,
which roughly doubles the number of stages a build needs.

---

## Design system

| Token | Hex | Role |
|---|---|---|
| Sumi (void black) | `#090A0C` | Primary background |
| Kiri (misty slate) | `#1E2024` | Surfaces, tabs, omnibox |
| Washi (rice paper) | `#E2E8F0` | Text |
| Inkan (seal red) | `#DC2626` | Used only for the "return to Mu" purge interaction, like a red ink seal |

Toggles should feel mechanical and deliberate. Closing the browser should feel
like ink dissolving, not like "Closing 12 tabs…".

---

## Roadmap

| | Item |
|---|---|
| ✅ | Upstream version resolver and verified tarball fetcher |
| ✅ | Patch engine with revert, re-sync and failure diagnostics |
| ✅ | Staged Windows CI and automatic GitHub Releases |
| ✅ | `0001` DuckDuckGo as the default search engine, local New Tab page |
| ✅ | `0002` history saving off by default |
| ✅ | `0003` sign-in, Translate, preloading and metrics off by default |
| ✅ | `0004` cookies and site data session-only; history, downloads and cache cleared on exit |
| ✅ | First full CI build with the patch set (`r6`) |
| ✅ | `0005` third-party cookies, DNT, WebRTC IP, HTTPS-Only, `<a ping>`, suggestions, background mode |
| ✅ | `0006` separate Windows profile folder |
| ✅ | `0007` Sumi theme and Mu New Tab page on every start; `0008` no API-key bar; `0009` no Chromium welcome screen |
| ✅ | Side-rail (vertical) tabs by default; New Tab search box |
| ✅ | `0019` quiet toolbar (Mu's own take on Chromium's toolbar) |
| ✅ | Windows setup wizard (Inno Setup) in a CI release |
| ✅ | First Android arm64 release (`r18`) |
| ✅ | Android 32-bit ARM APK for older and Android Go phones (`r21`) |
| ✅ | Android x86_64 APK for emulators and x86 Chromebooks (`r27`) |
| ✅ | Sumi (dark, grayscale) theme by default; Washi (light) in the installer |
| ✅ | Mu icons in the browser and the installer |
| ✅ | Minimal New Tab page |
| ✅ | Inkan "return to Mu" purge micro-interaction |
| ✅ | `0010` no blue accents, no profile button; `0011` no registry extensions, no New Tab footer |
| ✅ | Mu's name, icons and logos inside the browser (`branding/` overlay) |
| ✅ | Optional uBlock Origin Lite in the installer |
| ✅ | `0018` `mu.exe` instead of `chrome.exe` |
| ✅ | `0020` no Gemini in Chrome (glic); experimental field trials off |
| ✅ | `0021` Mu on Android: Sumi colours, Kage, Mu's name everywhere, Mu's New Tab page and seal, a new session on every start, ensō menu button, no first run |
| ✅ | `0022` Kage on Android: Mu's Kage mark, icons and page styling instead of Chromium's Incognito look |

---

## Acknowledgements

- [The Chromium Project](https://www.chromium.org/), which Mu is built on.
- [ungoogled-chromium](https://github.com/ungoogled-software/ungoogled-chromium)
  and its Windows port, which showed that a patch-based browser can stay
  current with upstream.
- [depot_tools](https://chromium.googlesource.com/chromium/tools/depot_tools.git)
  for `gclient`, `gn` and the toolchain plumbing.

## License

Project Mu's own code is released under the [MIT License](LICENSE). Chromium and
its components keep their own licenses (BSD-style and others). Every build
shows Chromium's full license notices at `chrome://credits`.
