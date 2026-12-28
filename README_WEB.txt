The Dollar General Heist 2D - Web (wasm) build
================================================

HOW TO PLAY
  This folder is a static web site. It MUST be served over HTTP: opening
  index.html straight from the file manager (a file:// page) can never work,
  because browsers block pages from fetching dgh2d.wasm / dgh2d.data there.
  (You would see "both async and sync fetching of the wasm failed".)

  The easiest way is the bundled local server:
      Linux / macOS (Mint, Ubuntu, ...):  ./serve.sh      (or: python3 serve.py)
      Windows:                            double-click serve.bat  (or: python serve.py)

  It serves this folder on http://127.0.0.1:8080/ and opens your browser.
  (serve.py is a plain Python 3 standard-library script; --port N picks a
  different port, --no-open only serves.) Any other static web server works
  too, e.g.  python3 -m http.server 8080  in this folder, then open
  http://127.0.0.1:8080/  (or .../dgh2d.html).

  Serving it from a public static host / web space works as well - the files
  are plain static content (~98 MB total, no single file over 100 MB).

PUBLISHING ON GITHUB PAGES
  This folder is a self-contained static site and works on GitHub Pages as-is,
  at the domain root OR in a repository sub-path (https://<user>.github.io/<repo>/)
  - every URL it loads is relative (dgh2d.js, dgh2d.wasm, dgh2d.data, assets/...).
  A .nojekyll file is included so Pages serves the files verbatim.

  Standalone repository (gh-pages / docs / main root):
    1. Copy the CONTENTS of this folder (not the folder itself) to the root of
       the repository (or to its docs/ folder) - index.html must sit at the
       published root.
    2. Commit + push (git add -A; git commit; git push).  First push is ~98 MB.
    3. On GitHub: Settings -> Pages -> Build and deployment -> Deploy from a
       branch, pick the branch and folder (/ or /docs).  Wait for the Pages
       deploy action to finish, then open https://<user>.github.io/<repo>/ .
    (Adding the same files to a gh-pages branch and pushing also works; an
    Actions "Deploy static content" workflow does too - no build step needed.)

  Inside an existing Pages site (for example a Next.js site's public/ folder):
    copy this folder to <site>/public/dgh2d/ so it is served at
    https://<user>.github.io/<site>/dgh2d/ .  Keep index.html, dgh2d.* and
    assets/ together in that folder.

  Notes:
    - GitHub's per-file limit is 100 MB (dgh2d.data is 92 MB) and Pages sites
      may be up to 1 GB - this build fits (98 MB total) but leaves little room
      for adding assets; rebuild + force-push instead of accumulating history
      if the repo grows.
    - The serve.* launchers are only for local preview; they are harmless to
      include (Pages ignores them) or you can leave them out.
    - Saves are stored per browser origin: saves made on github.io are NOT
      shared with localhost / the native builds (Continue on the hosted page
      starts with its own IndexedDB saves).
    - If a hosted page shows "Cannot start the game" or "Could not load the
      game files", check that index.html, dgh2d.js, dgh2d.wasm, dgh2d.data and
      assets/ were all uploaded to the same folder (and that the browser meets
      the requirements below).

REQUIREMENTS
  - Desktop Chrome / Edge 137+, Firefox 153+, or Safari 27+ / 27.4+ (the
    wasm game loop uses JSPI: WebAssembly.Suspending / promising). If the
    browser is too old the page shows a clear "Cannot start the game" panel
    naming the missing feature. Update the browser or use Chrome/Edge.
  - Keyboard: Arrows/WASD move, Z/Enter/Space confirm, X/Esc cancel/pause,
    C car form, Shift dash/fast-forward, F11 fullscreen.
  - Gamepad: standard mapping (D-pad/left stick, A confirm, B/Start pause).
  - Phone / tablet: see MOBILE (ANDROID / iOS) below - touch controls appear
    automatically on touch devices.
  - Audio starts on your first key press, click or tap (browser autoplay rule).
  - Window & fullscreen: the game canvas scales uniformly to fill the browser
    window (aspect preserved, letterboxed on black). Press F11 or
    double-click the canvas to toggle fullscreen (Esc also exits fullscreen).
    To boot straight into fullscreen once you press a key/click, open the page
    with ?env=DGH2D_FULLSCREEN=1 appended to the URL.

MOBILE (ANDROID / iOS)
  The same page runs on phones and tablets - no app install needed. Open the
  site in the mobile browser (the page must be served over https:// or
  http://localhost-like origins, e.g. GitHub Pages), or install it to the
  home screen for a fullscreen app-like launch (PWA):

    Android (Chrome):  menu (three dots) -> "Add to Home screen" / "Install app"
    iOS (Safari):      Share button -> "Add to Home Screen"
  manifest.webmanifest + icons/ are included for this (display: fullscreen,
  landscape orientation). The home-screen app keeps its own save data, just
  like the browser tab.

  Touch controls (shown automatically on touch devices; ?touch=1 forces them
  on for desktop testing, ?touch=0 hides them):
      LEFT  virtual D-pad (slide for diagonals, 8-way)
      A     confirm / talk / advance text (keyboard Z)
      B     cancel / open pause menu (keyboard X / Esc)
      DASH  hold to run / fast-forward text (Shift)
      CAR   toggle car form (C)
      LIGHT toggle flashlight (F)
      [ ]   top-right fullscreen toggle (Android Chrome / iPad Safari; iPhone
            Safari has no fullscreen API - use Add to Home Screen instead)
  The canvas scales uniformly to the window in both orientations; in portrait
  a small "Rotate for landscape" hint fades in at the top. Saves persist in
  the browser's IndexedDB per origin, same as on desktop.

  Requirements: Android Chrome 137+ (JSPI) or iOS Safari 27+ (JSPI). If Safari
  / iPhone / iPad cannot run the wasm build (no WebAssembly JSPI), the
  "Cannot start the game" panel switches to a Safari-specific note telling
  the player to get good and switch to Android (where the game works in
  Chrome 137+) or use desktop Chrome/Edge/Firefox/Safari 27+. That note only
  appears when the game actually fails to start; Safari with JSPI runs the
  game normally. Audio starts on the first tap. On iPhone, use Add to Home
  Screen for a fullscreen, chrome-free experience.

TROUBLESHOOTING
  - "Cannot start the game - opened directly from disk (file://)": run
    serve.sh (Linux/macOS) or serve.bat (Windows) instead of double-clicking
    index.html, and open the http:// address it prints.
  - "Could not load the game files": the page was served, but dgh2d.wasm or
    dgh2d.data could not be downloaded. Check that both files sit next to
    index.html in the folder you are serving, and that the server serves the
    whole folder (not just the .html).
  - "lacks WebAssembly JSPI": update the browser (Chrome/Edge 137+,
    Firefox 153+, Safari 27+) or open the page in another browser.
  - On Linux Mint: Firefox is the default browser and is fine when recent
    enough; if the panel reports missing JSPI, update Firefox (Update
    Manager) or install chromium (sudo apt install chromium) and open the
    same http://localhost:8080/ address there.
  - Saves live in the browser for the site address - if you switch from
    http://localhost:8080 to another port/host the saves start fresh.
  - Mobile: no touch buttons visible? The controls only show on touch
    devices; append ?touch=1 to the URL to force them on, or ?touch=0 to
    hide them. If the page says it lacks WebAssembly JSPI on Safari/iPhone,
    that browser cannot run the game: get good and switch to Android
    (Chrome 137+), or use desktop Chrome / Edge 137+, Firefox 153+ or
    Safari 27+ (or update iOS Safari to 27+ if your device supports it).

SAVES
  Save slots live in your browser's IndexedDB for this site's origin
  (virtual path /dgh2d/dgh2d_saveN.sav, mirrored to /persist). They persist
  across reloads and browser restarts on the same browser + site address,
  and are independent of native save files. Clearing site data deletes them.

FILES
  index.html / dgh2d.html   page (loads the game)
  dgh2d.js                  Emscripten runtime + asset pack loader
  dgh2d.wasm                compiled game + gary_gfx engine
  dgh2d.data                preloaded assets (web-optimized, see below)
  serve.py / serve.sh / serve.bat   local HTTP server launchers (local preview
                            only; not used on GitHub Pages)
  manifest.webmanifest      PWA manifest (Add to Home Screen / install app)
  icons/                    app icons (192/512, maskable, apple-touch 180)
  .nojekyll                 GitHub Pages marker (serve files verbatim)
  assets/video/deming/cutscene.mp4   Deming Park cutscene (HTML5 video
                            overlay; the original 499 TGA frames are not
                            shipped in the web build)
  README_WEB.txt            this file

NOTES
  - Every asset the game references is included (legacy BGM entries that no
    map/event/db references are omitted). For the web pack the textures are
    re-encoded as palette / 24-bit / RLE TGAs, and the few textures the game
    only ever draws smaller than their source resolution (enemy battlers
    clamped to 320x260, three pictures drawn at 20-50% scale) are
    box-downscaled to their on-screen size. Audio is Vorbis 56 kbps (BGM),
    q0 (BGS/ME) and q1 (SE). The native builds keep the original assets.
  - Total release size is ~98 MB (dgh2d.data ~92 MB, dgh2d.wasm 3.3 MB,
    cutscene 2.4 MB) so it stays under the 100 MB per-file limit common to
    static hosts.
  - The tab title shows "The Dollar General Heist 2D".
  - Debug query parameters (optional): ?dev=1 + ?args=--map 3 jumps to a map
    (dev hooks, also: --x N --y N), ?pdb=1 keeps the GL buffer readable for
    snapshots, ?touch=1 / ?touch=0 forces the touch controls on/off. See
    docs/WEB.md in the gary-lang repo.
