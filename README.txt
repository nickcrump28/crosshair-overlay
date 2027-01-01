Crosshair Overlay v1.30.0 - by simplysoul

NEW IN 1.30.0
  - Profiles: NPROF 10. g_prof_name (ini p<n>_name) and g_prof_pic (p<n>_pic = id of pic_<id>.bmp, 96x96, in the
    settings folder) sit beside the Profile struct. prof_move() reorders; unnamed ones keep the "Profile N" they
    had. The first three slots have the Load profile hotkeys. Empty slots have no ini keys.
  - Pictures: pic_load() decodes with GDI+ (jpg / png / bmp / gif, up to 60 MB) and turns phone photos upright
    (jpg_turn() reads the Exif tag). They stay on this PC: not in exports, reports or usage stats.
  - My theme (TH_CUSTOM, still number 7): theme_picture.img, ini theme_pic / theme_pic_name / theme_blur (0-10) /
    theme_strength (1-10) / theme_accent2 (-1 = mixed from the accent). DECO_PHOTO draws it behind the whole window.
  - Themes 29-31: Winter, Halloween, Summer. Seasonal: ini season_auto, season_theme (the one it put on),
    season_prev (yours), season_done (season + year already handled, so choosing another theme sticks).
  - Favorites: ini fav_styles = style numbers in the order they were starred.
  - Shape, Themes, My theme, Profiles and Panel pages scroll (g_pgs, g_page_end).
  - Publisher: Health > Adoption. Stacked bars per day (14 / 30 / 90) of players per version, from Usage lines
    only. A player counts on their newest version for 14 days after their last line.

NEW IN 1.29.7
  - Wording: SHIFT_NAMES[0] "Custom fade"; shift_desc() gives "<name>: N colors" for the Color page header,
    the Effects "Color set" row and status lines.

NEW IN 1.29.6
  - fx_grad_set() passed S.grad as a 0/1 flag, so the main layer's two-tone drew as a smooth blend: fixed.
  - render(): inside / outside measures the shape first (min / max radius of what's drawn, every 2nd pixel)
    and splits at 45% of that span. If the span is under 3 px or under 30% of the radius (rings, small dots,
    plain squares) it splits left / right instead. Smooth "from center" uses the same span.
  - Shape tiles: main_fx_begin() / l2_fx_begin() so every tile shows the layer's effect; ~15 fps redraw while
    a color-changing effect is on. Layer 2's rainbow / color shift no longer run ahead of layer 1.

NEW IN 1.29.5
  - Layer 2 effects: S.l2_anim (0 / 1 rainbow / 3-9 color shift), S.l2_grad (0 / 2 two-tone), l2_grad_color,
    l2_grad_dir. ini layer2_effect / layer2_twotone / layer2_color2 / layer2_split. l2_fx_begin() / l2_fx_end()
    set g_dyn_* and the gradient around layer 2's render (overlay and preview) and put them back.
  - Profiles: 4 new fields (NPFIELD 26). Recent looks saved with 22 fields still load (NPFIELD_OLD).
  - Not in crosshair codes (codes never held layer 2).

NEW IN 1.29.4
  - Color shift: S.anim 3..9 (3 = your color fading into S.grad_color, 4-9 = XSHIFT palettes). fx_color()
    returns the blended color (one trip round the palette every ~8 s at Medium). Profiles / recent looks keep
    it in the same "effect" field, so no new profile field. Codes: main bits say Rainbow (1); the 3rd tail
    character's bits 1-3 carry the palette + 1, so 1.29.3 and older fall back to Rainbow.
  - Color page "Color-changing" section (H_RAINBOW / H_XSHIFT); Effects > Color effect has a 6th choice, Shift.

NEW IN 1.29.3
  - Two-tone moved up front: Color page section (5 per row, 28 px split dots, split chip = H_GRADDIR),
    5th Color effect segment (S.grad = 2). Inside / outside now splits at 42% of the size (was 50%).

NEW IN 1.29.2
  - Accent (g_accent / ini ui_accent): 0 theme, 1-8 presets, 9 your own (ui_accent_rgb, Windows' color picker),
    10 match the crosshair (lightened / darkened to stay readable), 11-15 color-changing (SHIFT_STOPS, period
    36 / 18 / 8 s by ui_accent_speed; still while Reduce motion is on; the panel redraws about 11 times a second).
    ui_accent_per = 1: [theme_accent] t<theme>=<accent> per theme, falling back to ui_accent.
    accent_apply() puts the accent on g_th each paint (hover preview on the Panel page, live accents).
  - Two-tone: S.grad = 2 (ini gradient=2). render() turns the blend into a 1 px-soft split at the middle
    (across) or half the size (from center). Color page "Two-tone" row = TWOTONE pairs; Effects > Gradient
    has Smooth / Two-tone. Codes: an optional 3rd tail character (bit 0 two-tone, bit 4 parity); older
    decoders read only 2 characters, so they get a smooth gradient.

NEW IN 1.29.1
  - Motion 3 = Spin counter-clockwise (codes: the 2 motion bits already allowed it; 1.29.0 apps read it as Spin).
    Breathe strength: S.breathe 0..2 (ini "breathe"), BREATHE_AMP {0.06, 0.12, 0.22}. Profiles store it.
  - Effect timer: 33 ms (16 ms only while a click reaction runs), off while the crosshair is hidden.
  - Profile icons / color tiles draw the gradient and a tilted spin. The copied-code card previews the code
    on hover (draw_preview applies it to a saved copy of S and puts everything back).
  - Mini mode: ini mini_on (reopens at start), action "mini" (Keybinds), WS_EX_LAYERED alpha 150 after
    1.2 s with the mouse away, size -/+ and a color dot (saved colors, else presets).
  - Pins: pin icon on setting results in search; drag a pin chip to reorder (6 px before it counts as a drag).
  - Achievements: hover shows progress for Collector / Theme hopper / Regular.
  - Publisher: Health counts Feedback messages per version (good / needs work, newest comment). The News
    window's Post menu has "Pick a date and time..." (date/time pickers, local time) and "Edit the scheduled
    announcement" (loads [news_sched] back with its time and Remove setting; Save reschedules it).

NEW IN 1.29.0
  - Motion (S.motion, ini "motion"): 1 Breathe scales by 1 + 0.12 sin, 2 Spin rotates the sample point in
    render() (g_rot). The overlay window grows by 1.42x for Spin. Uses the Effect speed setting.
  - Gradient (S.grad / grad_color / grad_dir): render() blends the fill color per pixel into
    COLORS[grad_color], left-to-right or center-out. Main layer only. "Gradient" is the 4th Color effect.
  - Crosshair codes: an optional "-XY" tail (motion 2 bits, gradient 1, its color 5, direction 1, parity 1).
    Older apps read the first 13 characters and ignore the tail. Profiles store the 4 new fields.
  - Mini mode (window class CrosshairMini): WS_EX_NOACTIVATE + MA_NOACTIVATE so it never takes focus.
    It and the panel take turns. Position in ini mini_x / mini_y. Open: top bar button, tray menu, command.
  - Copied code offer: clip_check() on panel open / activate; once per code (ini clip_seen).
  - Pins (ini pins, max 6, titles from the search list): right-click any setting row (hover-help rows).
  - Feedback: News tab, sent with the report webhook, anonymous (no ID), once per version (ini feedback_ver).
  - Testers: the "Please test" note (now labelled "What to test" in the publisher) shows as a card in News.
  - Achievements: ini achievements (bits) + ach_styles / ach_styles2 / ach_themes / ach_days.
  - Announcements: the publisher News window has "Post" (now / in 1 or 3 h / tonight / tomorrow) and
    "Remove" (never / 1, 3, 7, 14 days). Scheduled ones wait in publisher.ini [news_sched] and go up on
    a 1-minute timer. Expiry is an "# expires: <unix>" line: 1.29+ apps hide it then, and the publisher
    also takes the file down ([news_live]) so older apps stop showing it too.

NEW IN 1.28.7
  - Preview: building heights are a share of the sky (42 / 72 / 32 %) instead of fixed pixels, and the
    scenery is clipped to the preview box, so nothing pokes out at small panel sizes.

NEW IN 1.28.6
  - Live announcements: news.txt is read from GitHub's API every 15 s while the panel is open (60 s
    closed) with If-None-Match, so unchanged answers are 304s that don't count against the 60/hour
    limit. The raw file (cached by GitHub for up to 5 min) is only a fallback when the API fails, and
    is ignored if the API answered in the last 6 min, so an old cached copy can't undo a new one.

NEW IN 1.28.5
  - PC lock: pc_code(id) = "p1-" + PBKDF2-SHA256(2000) of id + Windows MachineGuid (the GUID never leaves the PC).
    testers.txt can hold:
      owner-pc p1-...                      the owner's ID only works on these PCs (any PC until there's one)
      pc1 t1-<tester> p1-<pc> [p1-...]     a tester locked to their PC(s); older apps don't read pc1 lines
    App: owner = OWNER_HASH match AND (online: this PC in owner-pc lines, or no lines yet). The result is
    cached DPAPI-encrypted in ini owner_pc ('L' allowed, 'U' no lock yet, 'X' not allowed); an older
    id_cache counts until the first online check, so updating keeps the owner theme. Losing owner turns
    off owner themes/crosshairs (WM_SAVE_LATER).
    Unlocked testers send "Tester check-in" (tester hash + pc code, once a day) to the report channel.
  - Publisher: Testers window "Lock owner to this PC" (adds the owner-pc line for this PC's app ID).
    Check-ins lock testers (first PC wins) when Testers opens and every 5 minutes in the background.
  - Last page per top section saved as ini section_pages.
  - Esc order: help card / Show me / focus outline, then popups, search, slider/theme keys, then close.
  - Keyboard focus: Tab / Shift+Tab move an outline over the panel's controls (row then left-to-right),
    Enter / Space presses (a slider gets arrow-key focus). Ctrl+Tab switches pages.
  - settings.ini.good: copied after every good save; at startup a settings.ini that exists but has
    no [crosshair] section (empty / cut off) is replaced with it.
  - Reports and debug info: "Panel" (size, zoom, compact, reduce motion, open) and theme.

NEW IN 1.28.4
  - Resizing fix: Windows doesn't run its size loop for a WS_POPUP without WS_THICKFRAME, so the
    panel now does its own: WM_NCLBUTTONDOWN on an edge code starts it (SetCapture), WM_MOUSEMOVE
    moves the dragged edges (min size, kept on the work area), WM_CAPTURECHANGED ends it and
    saves ui_w / ui_h. Edges 8 px, corners 18 px; size cursors set in WM_SETCURSOR.

NEW IN 1.28.3
  - Free resize: WM_NCHITTEST returns edge/corner codes (6 px edges, 16 px corners), so Windows
    runs the normal size loop. Min 900x710, max the monitor's work area (WM_GETMINMAXINFO,
    WM_SIZING keeps it on screen). Size saved on WM_EXITSIZEMOVE as ui_w / ui_h in units before
    zoom, so the 75-115% zoom still applies on top. On open, a size too big for the screen is
    shrunk first. Themes > Panel > "Reset size" goes back to 950x726.
  - Page slide: switching top pages (group change) slides the page 56 px in from the side you
    moved toward over 280 ms, clipped to the content card. Within a page: the old rise + fade.
  - Color page: "Match theme" chip -> menu: theme accent / theme's second color.
  - Themes > Panel > Crosshair tiles: Theme colors (1.28.2 look) or My color (ini ui_tiles).

NEW IN 1.28.2
  - Theme art: ui_deco is drawn over the content side (0..content card + 40 px, faded into the
    side column) instead of the whole window, so scenes placed at the right/bottom edges land
    in the content card. The side column gets the theme's accent glows.
  - Content card fill 0.56 (0.50 light themes; Launcher keeps 0.72). Solid cards on every
    themed background are frosted (0.84 static, 0.80 animated).
  - Style tiles: icons in the theme's ink (text tinted with accent), owner styles in gold;
    the selected / hovered tile uses your crosshair color.
  - theme_mini redrawn as the launcher layout (top bar, content card with tiles, side panel
    with preview and Done, bottom bar), with the theme's art.
  - Splash: DECO_PLAIN (Launcher) gets its own look instead of the grid + embers fallback.

NEW IN 1.28.1
  - Eyedropper (Color > Pick from screen): hides the panel, takes a still of the whole virtual
    screen (BitBlt, no hooks), shows an 11x11 magnifier; click / Enter picks, Esc / right-click /
    Alt+Tab cancels, arrow keys move 1 px (Shift: 10). The panel doesn't auto-close meanwhile.
  - Color code field: click the hex code, type or Ctrl+V, Enter. 3-digit codes work (#f08).
  - Saved colors: right-click for Use it / Name it / Remove name / Copy code / Remove.
    Names live in [color_names] in settings.ini (RRGGBB=name).
  - Tips: "Show me" opens the feature (search, commands, the right page) and outlines it
    for ~3 seconds with a short instruction.

NEW IN 1.28.0
  - Startup: the owner/tester check (PBKDF2, 200k rounds) is cached DPAPI-encrypted in
    settings.ini "id_cache", so it runs once per PC instead of every start (~500 ms -> ~300 ms).
  - Color page: HSV wheel + SV square (drag), hex code, "More..." opens the Windows picker.
    Recent colors (ini recent_colors) and up to 8 saved swatches (ini saved_colors).
  - Sliders: value bubble while dragging; click one, then Left/Right nudge it (Esc lets go).
  - Search: jumping to a setting shows a breadcrumb for 4 seconds. Pages keep their scroll.
  - Smart tips: one tip at a time above Done, only for features not used yet ([tips] in the ini).
  - Profiles: empty slots are dashed with "+"; click to save the current crosshair there.
  - Bottom bar: Showing/Hidden, the monitor size and whether Roblox is open.
  - Backups: settings folder\backups\settings-YYYY-MM-DD.ini, once a day, last 7 kept.
    Settings > About > Restore... copies one back (current saved as settings-before-restore.ini)
    and restarts.
  - Publisher: a pill next to Health shows the newest release's crash-free streak
    (crashes, days since release, PCs using it), refreshed every 5 minutes.

NEW IN 1.27.2
  - changelog.txt: a heading is "vX.Y" or "vX.Y.Z" followed by a space (so "v1.27.1:" inside
    a line is no longer read as a heading). Patches can have their own heading now; "Installed"
    goes on the exact version if it has one, otherwise on its vX.Y heading.
  - What's changed: long lines wrap instead of being cut off with "...".

NEW IN 1.27.1
  - Command palette: up to 32 results with a scrollbar and "x of y" hint; wheel scrolls;
    the last 3 commands run come first (ini cmd_recent).
  - Setup step 3: press a picked key to see "Works!"; clashes / game-key warnings show on
    that key's card (kb_capture sends them there while the setup is open).
  - Panel position: only restored if the whole panel fits on that screen; WM_DISPLAYCHANGE
    re-centers it if under 70% is visible.
  - What's this? no longer forces Preview: with News open it explains News (and the
    Preview / News tabs). Spot rects are cleared each frame so hidden parts aren't shown.
  - Themes page: arrow keys move a focus ring and preview that theme instantly; Enter / Space
    uses it; Esc cancels.
  - Accent color also on the "Saved" check and the setup's done screen.
  - Compact: side preview max 150 px, profile rows 42 px.
  - Preview right-click: menu (next color, bigger, smaller, test, background, copy code,
    show / hide). Shift+right-click = next color.
  - Panel timer: nothing while minimized; 4 redraws a second max while in the background.
  - Changing a Panel setting stores ini ui_trial (time); if the next start finds a crash
    report within 15 minutes of it, accent / compact / motion / peek / panel size reset and
    a notification says so.

NEW IN 1.27.0
  - First-time setup (replaces the old tour): crosshair, color, two hotkeys (show / hide,
    open panel), done. Runs once (ini tour_done); Themes > Panel or the command palette can
    run it again.
  - What's this? (? in the top bar, F1): numbered parts; click one for an explanation card;
    arrow keys / Next step through; Esc leaves.
  - Command palette: Ctrl+Shift+P. Keybind actions, open pages, check updates, copy / paste
    code, report, animations, compact, setup, exit. Shows each action's key if it has one.
  - Compare: hold Shift over a crosshair tile; the side preview splits into "Now" / that one.
  - Preview: wheel = size, Shift+wheel = thickness, right-click = next color (with a hint).
  - "Saved" check in the bottom bar for a moment after any change.
  - Themes > Panel (new section, tab 12): accent color (ini ui_accent 0-8, 0 = the theme's),
    compact layout (ui_compact: page content drawn at 88%), reduce motion (ui_calm: no
    glides / fades / ripples / shimmer, theme art frozen), preview themes on hover (ui_peek),
    remember panel position (ui_pos_on, ui_x / ui_y; snaps within 18 px of screen edges;
    "Center it now"), panel size.

NEW IN 1.26.0
  Publisher
  - Rollout: All at once / 50% / 25% / 10%. The publisher writes rollout.txt in the repo
    ("v1.26.0 25 0") BEFORE creating the release. Players' apps pick a fixed place in line
    (0-99, from their report id) and only take the version when their number is below the
    percent; otherwise they stay on the newest version they're allowed. Testers ignore it.
    It steps 10 -> 25 -> 50 -> everyone every 24 h while the publisher is open (checked every
    5 minutes), unless the version got auto-paused. The card under the form has "Next step"
    and "Everyone now". Auto-pause counts the first hour from when players could get it.
  - When: Now / Later (date + time). Later: the release goes up on GitHub right away but
    apps wait until that time (works even if your PC is off); the Discord post is saved and
    sent when the time comes, if the publisher is open, or the next time you open it.
    "Release now" on the card skips the wait.
  App
  - Line icons for every page (and next to each section), frosted top / bottom bars (the
    theme art, blurred), accent glow + underline on the selected page and the Done button,
    click ripples, toasts (bottom right, slide away after a few seconds), skeleton
    placeholders while the update check or announcements are loading.

NEW IN 1.25.0
  - Recent (bottom left): the last 6 crosshairs you used (ini [recent_looks]). Changes within
    20 s count as one step; going back to one is itself a step, so it can be undone too.
  - Bell: notifications list (ini [notes], last 8): announcements, "update ready", "updated
    to", "went back to". Opening it marks them read.
  - Ctrl+K (or Ctrl+F, or just typing): searches settings, crosshair styles, themes (only the
    ones this PC can use) and saved profiles. Styles, themes and profiles apply right away.
  - Preview backgrounds: the 4 dots under the preview (ini preview_bg 0-3).
  - Updates page: "Install updates" = Right away / Next start / Ask me (ini upd_when; Ask me
    = auto_update 0). "Go back to vX" appears while the previous exe (.old) is still next to
    the app; it uses the same rollback as a crashing update and skips the version it left.
    A skipped version shows "Install it again".
  - Hover help: cards with the setting name and, for Size, Thickness, Opacity, Outline, Glow,
    Auto-contrast and Cover game crosshair, a small before / after.
  - Page changes fade in; the pill, section and side-tab highlights glide.

NEW IN 1.24.0 - new layout (launcher style)
  - Top bar: your crosshair + menu, back / forward arrows (tab history), four pages
    (Crosshair, Themes, Profiles, Settings), a bell for announcements, window buttons.
    Each page lists its sections at the top of the content card (Crosshair: Shape, Color,
    Size & Look, Effects; Settings: Keybinds, FPS Boost, General, Updates). Keys 1-0 and
    Tab still jump between all ten sections.
  - Right panel: Preview (live preview, Copy crosshair code, your profiles like a friends
    list, Done) or News (latest announcement + this version's release notes). A new
    announcement switches the panel to News by itself.
  - The circle at the top right is your crosshair: click it to hide / show it in game.
  - Bottom bar: What's new, update status, version, Report a problem.
  - 1.24.1: the update status opens its own Updates page (status card with Check now /
    Restart to update, when it last checked, auto-install, tester invite / Q/A tester tools,
    recent versions). Settings > Updates is now Settings > About (version, debug info,
    full changelog, Remove everything).
  - New theme 28 "Launcher" (plain dark, blue highlights): the default for new installs.
    Existing players keep their theme. Every theme still works with the new layout.

NEW IN 1.23.0 - more themes
  - For everyone (theme numbers 23-27), all animated:
      Daylight  light theme: blue sky, drifting clouds, a soft sun
      Sunset    dusk sky going orange, sun sinking behind two layers of hills
      Forest    three rows of pines, mist, blinking fireflies
      Terminal  amber CRT: lines of "text" typing out, blinking cursor, scanlines
      Candy     light pastel theme: falling sprinkles, rising bubbles
  - Themes tab: on PCs that have tester or owner themes, an "All / Special" switch in the
    heading; Special holds the tester and owner themes (it opens on Special when one of
    those is in use). Everyone else sees no switch.
  - "Owner" labels use a darker gold on the light themes so they stay readable.

NEW IN 1.22.0
  Tester-only themes
  - Blueprint (drafting grid, sweeping scan line, a drafted crosshair), Glitch (scanlines,
    red/cyan glitch bars, static) and Code Rain (falling green code). All animated.
  - Only shown on the Themes tab when the PC is a Q/A tester (marked "Testers only"). If a
    PC stops being a tester while using one, it switches to Aurora.

  Owner-only crosshairs
  - Crown, Bolt, Heart and Shuriken: shown (with a gold "Owner" label) only on the PC whose
    tester ID is simplysoul's. The ID isn't in the source as-is: OWNER_HASH is the same slow
    one-way hash testers.txt uses. On any other PC those shapes don't exist; a share code,
    profile or backup that uses one falls back to Dot.
  - Owner-only themes (1.22.1): Gold Rush (black & gold, a sliding light band, twinkling
    glints), Throne (royal purple, a big crown whose jewels glow in turn, rising motes) and
    Soul (deep blue, slow drifting lights and wisps). Shown with a gold "Owner" label on the
    Themes tab, only on the owner's PC; anywhere else a saved owner theme becomes Aurora.
    The Themes tab switches to 8 columns when there are more than 21 tiles.
  - To move them to another PC: get its ID (tray > Copy my tester ID) and put its hash in
    OWNER_HASH (python: "t1-" + hashlib.pbkdf2_hmac("sha256", id.lower().encode(),
    b"CrosshairOverlay/testers/v1", 200000, 12).hex()).

NEW IN 1.21.0
  Exact line in crash reports
  - The player exe carries a small table (lines.bin, ~46 KB) of which line of crosshair.c
    each piece of code came from (make-symbols.py builds it from a -g build; the final
    exe is still stripped, and build.sh checks the code is identical).
  - Crash reports get a "Where in the code" part, e.g.
    "crosshair.c line 4120 (render_shape), called from line 3001 (ui_paint) < ...".
    The crash key stays based on the plain-English reason, so the same crash still
    groups into the same Discord thread after lines move.

  Auto-pause a bad release (publisher)
  - While the publisher is open it checks every 5 minutes. If the newest release is less
    than an hour old and 3 or more PCs crashed on it (or had it undone), it pauses it:
    GitHub marks it a pre-release named "(paused)" and makes the previous version the
    latest again, the version is added to pulled.txt in the repo, and the bot posts it in
    the report channel. You get a popup.
  - Players' apps read pulled.txt: nobody installs a paused version, and apps already on
    it go back to the newest version that isn't paused (testers too).
  - To un-pause: History > Release to everyone (or publish that version to everyone again),
    which also takes it out of pulled.txt. To stop a version for good, publish a fixed one.
  - On/off: Health > "Auto-pause bad releases" (top right). It only runs while the
    publisher is open, and needs the Health bot + your GitHub token.

  "What changed?" (publisher)
  - Next to What's new. Compares this version's source (built into the publisher) with the
    crosshair.c on GitHub (the last version you published), function by function, and lists
    which parts of the app changed, e.g. "Color tab (3), crash / bug reports (4)", plus how
    many functions changed / are new / were removed. Yes copies it, to write the notes from.

  Version notes for testers
  - With "Testers only" picked, a "Please test" box appears: what testers should try. It's
    added to the test build's release text (and remembered for next time).
  - Testers' apps show it in Updates under Q/A tester ("simplysoul asks you to test: ..."),
    and their "Looks good" and problem reports say what they were asked to test.

NEW IN 1.20.0
  Tester invite codes
  - Publisher > Testers > "Make invite code": makes a code like K7QM-2XPA-9HDR (copied for
    you), saves it to testers.txt right away, good for 7 days. Only a one-way hash of the
    code is in the public file.
  - The player enters it in Updates > Tester invite (or tray menu > Enter a tester invite
    code). Their app checks it against testers.txt, becomes a tester, and posts
    "Tester invite used" with their ID to the report channel.
  - Next time you open Testers (with the Health bot set up), the code's line is swapped for
    that player's ID. That's what makes it one-time: after the swap the code is gone, and
    whoever used it first is the one who's kept.

  Crash threads (needs the Health bot + your GitHub token)
  - Every crash/error gets a "crash key" (the same reason = the same key, on every PC and
    version). It's in the report's footer.
  - Health starts a Discord thread for each kind of crash and saves crash-threads.txt
    (key -> thread) to the repo. When a player's app hits a crash that already has a thread,
    the report goes into that thread instead of the channel. If posting into the thread
    fails for any reason, it goes to the channel like before.
  - Thread names keep a running count, e.g. "2x (2 PCs) - The app crashed while ...".
  - The bot needs three more permissions in the report channel: Create Public Threads,
    Send Messages in Threads and Manage Threads. Health tells you if they're missing.

  Mark as fixed
  - In Health, click a version's problem line > "Mark as fixed". It's stored on your PC
    (publisher.ini [fixed]) as "fixed after vX" (the newest version that had it), the bot
    says so in the thread and renames it "Fixed after vX".
  - If that crash shows up in a newer version, Health shows "Came back" in red, the row
    turns red, and the thread is renamed "Came back in vY" (and reopened).
  - Click it again for "Not fixed after all" or "Open its thread in Discord".

PUBLISHER UPDATE (no new player version): Test bot
  Health has a "Test bot" button (on the setup screen and at the bottom of the
  dashboard). It checks, one step at a time: the token, that the bot can see the
  channel, that it can read old messages, and that "Message Content Intent" is on
  (reports come through with text). Each failed step says what to fix.
  Online status: while the publisher is open, the bot keeps a live connection to
  Discord, so it shows as Online ("Watching crash reports"). Close the publisher and it
  goes offline - something has to be running for a bot to be online. The dot on the
  publisher's Health button is green while it's online. This connection doesn't read
  or post anything; it uses no intents.

NEW IN 1.19.0
  - Colorblind mode (Color tab): Off / Red-green / Blue-yellow / No color. Colors that
    are hard to see for that type are faded, and picking a mode switches the crosshair
    to one that stands out (Yellow / Red / White) with the dark edge on.
  - Safe mode: hold Shift while opening the app and say Yes, or tray menu > Restart in
    safe mode. Settings and keybinds start at the defaults and nothing is saved over the
    real ones. A bar at the bottom offers "Restart normally" or "Keep these" (the old
    settings are backed up as settings-before-safe-mode.ini first).
  - Live announcements: the app checks news.txt every minute while the panel is open,
    every 3 minutes otherwise, and right away when you open the panel. New, changed or
    removed announcements show up without restarting. (Uses the GitHub API at most every
    2 minutes; in between it reads the raw file with a cache-skipping link.)
  - Smaller download: about 980 KB -> 650 KB (icon and background images recompressed,
    the crash symbol table no longer padded to 128 KB). Same code, no packer (packers
    upset antivirus).
  - Startup time: logged on every start ("started in 235 ms ..."), shown in Copy debug
    info, and sent with usage stats. The publisher's Health window has a Startup column
    per version (orange over 3 s) and says when some PCs start slowly.

NEW IN 1.18.1 - Cleaner look
  The settings panel was toned down: no glow or neon outlines, no HUD brackets
  or "LIVE PREVIEW" badge, plain title case instead of spaced-out capitals,
  settings in a simple list instead of a box per row, quieter buttons, and
  shorter descriptions (the longer explanations are still in the hover tips).
  Theme background art is kept but faded behind the settings.

NEW IN 1.18.0 - Publisher: Health (crash dashboard)
  The publisher has a new "Health" button. It reads your bug-report Discord channel
  and shows, for each version: players (from usage stats), crashes, errors, updates
  undone, problem reports, Roblox crashes and tester "looks good" - plus the most
  common crash reason. Red = 2+ PCs crashed or an update was undone.

  One-time setup (needs a Discord bot that can READ the report channel; webhooks
  can only post):
    1. discord.com/developers/applications -> New Application ("Crosshair Health").
    2. Bot -> Reset Token -> copy it. Turn on "Message Content Intent" on that page.
    3. OAuth2 -> URL Generator: tick "bot", then "View Channels" and
       "Read Message History". Open the generated link and add it to your server.
    4. Discord Settings -> Advanced -> Developer Mode on. Right-click the bug-report
       channel -> Copy Channel ID.
    5. Publisher -> Health -> paste the token and channel ID -> Save & load.
  The bot token is stored DPAPI-encrypted on your PC only (like the GitHub token)
  and is never put in the exe, the source bundle or GitHub. It reads the last
  1000 messages. If the token ever leaks: Bot -> Reset Token, then Change bot.

NEW IN 1.17.1 - Hotfix: tracking lag
- The crosshair window was owned by the main thread, and every mouse move was a queued (async) request to it.
  1.17.0's menu/contrast watcher sampled the screen 30x a second on that same thread, so moves waited in line.
  Now the mouse-follow thread creates and owns the crosshair window (moves are applied instantly, it checks the
  mouse twice per screen refresh) and the menu/contrast watcher runs on its own background thread and only posts
  its decisions. Measured in a test with the panel open + effects on: 21 ms -> 7 ms typical, 45 ms -> 12 ms worst.
- Fixed a timing slip in Esc-menu detection (the "before" brightness is always from before the key press).

NEW IN 1.17.0 - Layers, auto-contrast, menu/chat hiding, backups, debug info, publisher history
- Crosshair layers: the Crosshair, Color and Look tabs have a Main / Layer 2 switch next to the heading. In
  Layer 2 you pick its shape (or "No layer"), its color and its size; thickness, opacity, outline and effects
  are shared. It's drawn on top of the main crosshair, in the preview and in profiles (layer2_style/_color/_size;
  -1 = none). Share codes still only carry the main crosshair.
- Auto-contrast (Color tab, off by default): 10 times a second it looks at the spot behind the crosshair. If your
  color would blend in (contrast ratio under 1.6) it turns white or black until it stands out again (over 2.2).
  Not with Rainbow. Layered windows aren't in that picture, so the crosshair itself is never measured.
- Hide in Roblox menus & chat (Effects tab, on by default), only while Roblox is in front:
  Esc -> if Roblox's window gets clearly darker within 0.8 s (the menu's dark overlay), it hides; it comes back
  on Esc or when the window gets bright again (Resume). "/" hides it while you type; Enter, Esc or a click
  brings it back. Keys are only read with GetAsyncKeyState (no keyboard hook), nothing is stored or sent.
- Profiles tab heading: Export... saves every setting, profile and keybind to a .ini file; Import... loads one
  (asks first) and uses it right away. Things that belong to the PC (install id, tester state, update/news
  state, music file path) are never exported or overwritten.
- Updates tab: Copy debug info puts a short block (version, tester, Windows, screen, Roblox + FPS settings,
  crosshair + layer, setup, last problem) on the clipboard, formatted for Discord.
- Publisher: History lists the newest 10 GitHub releases (Everyone / Testers only, date, downloads). Test builds
  have "Release to everyone": it downloads that exe from GitHub and publishes it like the Publish button
  (GitHub release becomes the normal one, Discord post with its notes, ping per the switch). Others: Open on GitHub.
- Fixed: labels with letter spacing ("PANEL SIZE", "LIVE PREVIEW"...) were measured without the spacing and cut off.

NEW IN 1.16.3 - Hotfix: crosshair position back to 1.15.1
- 1.16.1 and 1.16.2 changed how the crosshair follows the mouse (1 ms position updates, a "Roblox mouse lock"
  guess, a built-in 1 px shift). The fast async updates could pile up and lag far behind, and the lock guess
  could hold the crosshair in the middle of the window. All of that is removed: the mouse-follow code (mover)
  and the position (target_point) are exactly 1.15.1's again, plus only the optional Fine-tune nudge (0 / 0 =
  1.15.1's position; reset to 0 for everyone on this update, nudge_v=3).
- Every crosshair is centered on the middle of the mouse's pixel, at every thickness (measured in a test: mouse at
  pixel 700,400 -> crosshair center 700.5,400.5 for all styles). Even thicknesses (2, 4, 6) get soft edges
  instead of sitting half a pixel up-left like 1.15.1. The thin 1-px parts (Cross-Dot lines, Shotgun Spread
  dashes) and the cover patch use the same center as the rest of the crosshair.

NEW IN 1.16.2 - Hotfix: follow-mouse alignment
- Follow mouse puts the crosshair 1 px right and 1 px down of the Windows mouse point (FOLLOW_FIX_X/Y in
  crosshair.c), which is where Roblox's cursor points. Same for every style (all 34 are symmetric around their
  center pixel - checked). Applies in shift-lock / first person too; Center mode is unchanged.
- Fine-tune position is reset to 0 / 0 once on this update (nudge_v=2), since 0 / 0 is now the right spot.

NEW IN 1.16.1 - Exact centering
- All 34 crosshairs are drawn centered on the middle of the mouse's pixel. Before, even thicknesses (2, 4, 6)
  and the thin 1-px parts (Cross-Dot lines, Shotgun dashes) sat half a pixel up-left; the cover patch too.
  Even thicknesses now have soft edges instead of being shifted. (Checked by measuring every shape's center.)
- Look tab > Fine-tune position: X / Y nudge, -10..+10 px (nudge_x / nudge_y), for games whose own cursor
  or aim point isn't exactly on the mouse point. Works in Follow mouse and Center.
- Follow mouse: checks every 1 ms while the mouse moves (so it doesn't trail behind), once per screen refresh
  when still. In Roblox shift-lock / first person (Roblox keeps snapping the mouse to the middle of its window),
  the crosshair now stays exactly on that middle point instead of jittering while you turn.

NEW IN 1.16.0 - Clear crash reasons and easier reporting
- Crash reasons in plain words. The exe now carries a table of its own function names (symbols.bin, made by
  make-symbols.py; build.sh links twice so the code doesn't move). When the app crashes it logs:
    CRASH: the app crashed while drawing the settings window (in ui_paint)
    CRASH why: it used something that wasn't set up yet (empty pointer, reading address 0x0)
    CRASH before: opened the settings panel (40s ago) > Themes tab (12s ago) > picked a theme (2s ago)
    CRASH fix: what the player can try (graphics driver, overlay, antivirus...) or "this is a bug in the app"
    CRASH detail: exception code, address and the call stack with function names (for you)
  If it crashes inside another program's DLL (NVIDIA/AMD/Intel driver, RivaTuner, Discord/Steam/OBS overlay,
  Nahimic, antivirus...), it names the program and what to try. The "before" trail is the last few things the
  player did (tabs, clicks, keybinds, Roblox starting/closing, updates).
- Discord reports are now a card: a title and color per type (crash red, error orange, update undone yellow,
  player report blue, Roblox crash purple), then What happened / Why / What to try / The player says, then
  fields: Before it happened, Version, Windows, Screen, Roblox, Crosshair, Setup, and the install id.
  The first line still pings you with the type, version and a reference (e.g. ref `3d55-KBCM`).
  report.txt starts with the same summary. (Relay users: the relay must forward "embeds"; see the worker file.)
- Report a problem window: 1. What's wrong (required), 2. How often, 3. What were you doing (both one click,
  optional), 4. Anything else (optional text). F1 in the panel or searching "report" opens it. After sending,
  the player sees a reference code to quote to you.

NEW IN 1.15.1 - Version history + numbering
- changelog.txt (the Updates tab list) now has one entry per release line: "v1.15  Title", with its fixes folded
  in, instead of every small version. Write new entries the same way: add lines under the current "v1.xx" heading
  for fixes, and start a new "v1.yy  Title" heading for a feature release.
- Version numbers: fixes and small changes = +0.0.1 (1.15.1, 1.15.2 ...), new features = +0.1.0 (1.16.0).
  The publisher now warns before publishing a version that skips numbers or is older than the last one you
  published (it checks published.txt).

NEW IN 1.15.0 - Search, hover tips, last tab, first-run tour
- Search box in the top bar: click it, press Ctrl+F, or just start typing a letter. Results show the setting
  and its tab; click one (or arrow keys + Enter) to jump there, and that setting glows for a moment.
  Esc clears the search. Search terms include common words (e.g. "fps", "obs", "uninstall", "rainbow").
- Hover tips: rest the mouse on a setting for about half a second to see a short explanation.
- The panel reopens on the tab you used last (saved as last_tab).
- First-run tour (brand-new installs only, once): 3 steps (pick a crosshair, Keybinds, Done) with a spotlight.
  Skip any time with Skip tour or Esc (saved as tour_done=1).

NEW IN 1.14.0 - Clearer reports, usage stats, tester tools
- Automatic reports are labelled by what happened: "App crash", "Update undone", "Error" or "Roblox crash",
  with a "What happened:" line taken from the log (e.g. "update: v1.13.2 didn't start properly ..."). Reports
  from testers also say "tester". (If you use the relay worker, paste the new report-relay-worker.js too.)
- General tab > Share anonymous usage stats (off by default). When a player turns it on, the app posts one
  short line a week (and after each update) to Discord: version, tester or not, Windows 10/11, screen size and
  Hz, theme, crosshair style, panel size, FPS cap / boost, Roblox-only, hide-from-recordings, and a scrambled
  6-character user id (so you can tell people apart without knowing who they are). No ping, no file.
  It goes to STATS_WEBHOOK_URL in webhook.h, or to the bug-report webhook when that's empty.
  Tip: make a #stats channel + webhook, put it in webhook.h, rebuild. Search the channel (e.g. "theme Aurora").
- Q/A testers: a "Q/A TESTER" badge in the header, and on the Updates tab a tester row with
  "Looks good" (posts a check-in for this version, no ping, once per version), "Problem..." (opens the report
  window; the report is marked tester) and a TEST BUILDS switch to pause test builds and get normal releases.

NEW IN 1.13.3 - Update safety net fix
- After an update, closing the app normally (tray Exit, sign out, shutdown) now always counts as "this version
  works". Before, closing it within about 5 seconds of the loading screen ending didn't count, so opening and
  closing a fresh update 3 times in a row rolled it back to the previous version and skipped it, even though
  nothing crashed. Rollback now only happens after a crash, or 3 starts that never closed normally (killed / hung).

NEW IN 1.13.2 - Recent codes, source on GitHub, Read more links, scrambled tester list
- Profiles tab > Recent codes: the last 10 crosshair codes you pasted, each with a little preview. Click one to
  switch to it, hover and click x to remove it (saved as recent_codes).
- Publishing now also pushes this version's source code to the GitHub repo (one commit, then the release tag
  points at it), so the release's "Source code (zip)" is the real source. CrosshairPublisher.exe carries the
  source of its own version (build.sh packs it with make-source-bundle.py; Discord webhook URLs are removed
  and testers.txt / news.txt are never included). If you publish an exe of another version, the source step
  is skipped and log.txt says why. The repo also gets a README.md with a download link.
- GitHub release text ends with "Read more: everything that changed" (changelog.txt at that version) and the
  Discord post's title + "Read more & download" link open the GitHub release page.
- testers.txt: IDs are replaced by a one-way scrambled form (t1-..., PBKDF2-SHA256, 200,000 rounds) when you
  save in the publisher, so nobody can copy a tester's ID from the public file. Only your GitHub token (kept
  encrypted on your PC) can change the file. Testers need v1.13.2+ to be recognised by a scrambled entry.

NEW IN 1.13.1 - New layout, share codes, Roblox-only mode, announcements
- Settings window redesigned: header + tab bar along the top, live crosshair preview (real size) always
  visible in the left column with "Now using" and Done under it. Text sizes itself so labels never get cut off.
- Share codes (Profiles tab, and the tray menu "Copy crosshair code"): a short code like CO-XXXX-XXXX-XXXXX
  holds style, color, size, thickness, outline, opacity and effects. "Paste code" applies a friend's code.
- General tab > Show crosshair: Always / In Roblox only. In Roblox only hides it whenever another window is in
  front or Roblox is minimised (saved as only_in_roblox).
- Announcements: in CrosshairPublisher click "Announcement...", write a short message, Save. It's stored as
  news.txt in the GitHub repo. Players' apps read it at launch / update checks, show it once as a popup, then
  as a banner at the bottom of the settings window until they close it. Lines starting with # are ignored;
  empty the file and Save to take it down.

NEW IN 1.13.0 - Themes and a smaller panel
- 5 new themes (numbers 12-16), all gently animated with frosted-glass cards: Aurora (northern lights over
  mountains), Galaxy (nebula, stars, ringed planet), Ember (rising sparks, firelight), Deep Sea (light rays,
  bubbles), Sakura (falling petals, branch, moon). Each also has its own loading-screen art.
- Every theme's background gets a soft vignette for depth.
- Smaller settings window: opens at 85% by default; the - / + buttons next to the close button step through
  75 / 85 / 100 / 115 % (saved as panel_size). Still shrinks further on short screens.
- Themes tab: smaller tiles, 7 per row, so all 17 themes fit.

NEW IN 1.12.9
- Bug reports go straight to the Discord webhook again (BUG_WEBHOOK_URL); the relay is optional.
- After taking over from an older running copy, a popup says where the old file is; the app no longer searches
  Downloads / Desktop or deletes files there.

NEW IN 1.12.8
- The app is just CrosshairOverlay.exe now (the version is inside the exe, not in its name). The publisher uploads
  it to GitHub and Discord as CrosshairOverlay.exe and finds the newest one next to it by the version inside.
- Updates at every launch: the app checks GitHub as soon as it starts; if there's a newer version it installs it
  and reopens right away (popup "Updating to vX..."). Later checks every 6 hours still just offer the update.
- Newer version takes over: opening a newer exe while an older one runs closes the older one (WM_CLOSE to its
  window; works with every old version) instead of "already running", then a popup says where the old file is
  so the player can delete it. (The app doesn't search other folders or delete files itself.)
- Start with Windows (General tab): HKCU\Software\Microsoft\Windows\CurrentVersion\Run, starts with
  --autostart (no intro, no panel). The entry follows the exe if it moves.
- Updates tab: version + update status, Check now / Restart to update, auto-install switch, tester status, the
  changelog built into the exe (changelog.txt, resource 13; add the new version at the top for each release),
  and "Remove everything..." (puts back Roblox's cursors, frame-rate setting, boost flags, GPU choice, removes
  Start with Windows and the app's settings folder, then shows the exe to delete). Needs Roblox closed.
- UI cleanup: loading screen + loading music moved to the Themes tab; General is shorter; the window is 672 px
  tall (fits 1366x768 laptops); tighter sidebar.
- Tester list is read straight from GitHub's API (no 5-minute cache); the cached raw file is the fallback.
- Bug reports go straight to your Discord webhook (BUG_WEBHOOK_URL in webhook.h), like before. Optional upgrade:
  the relay (see BUG REPORT RELAY) keeps the webhook out of the exe; once REPORT_RELAY_URL is set, it's used instead.
- Update safety net: closing the app normally (after 5 s) also counts as "this version works", so closing it
  quickly a few times right after an update no longer rolls it back.

BUG REPORT RELAY (Cloudflare Worker, free) - one-time setup
- dash.cloudflare.com (free account) > Workers & Pages > Create > Create Worker > name: crosshair-reports > Deploy.
- Edit code > delete what's there > paste all of report-relay-worker.js > Deploy.
- Settings > Variables and Secrets > Add:
    Type Secret, name DISCORD_WEBHOOK, value = your bug-report Discord webhook URL
    Type Text,   name PING_USER_ID,    value = 329379772826124288
  > Deploy.
- Copy the worker's address (https://crosshair-reports.<your-name>.workers.dev), put it in webhook.h as
  REPORT_RELAY_URL, rebuild. Opening that address in a browser should say "report relay is running".
- Then delete your old bug webhook in Discord and make a new one for the relay (the old one was inside
  earlier exes, so treat it as public).

NEW IN 1.12.1
- Q/A test build: same as 1.12.0, only the version and release notes changed (checks that tester updates work).

NEW IN 1.12.0 - Safer updates, Q/A testers, separate publisher
- Update safety net: after an update the previous exe is kept as <exe>.old while the new version is on
  probation (update\probation.ini). If it crashes, or doesn't run for 45 s three starts in a row, the next
  start swaps the old exe back, skips that version on this PC (skip_update in settings.ini) until a newer one
  is published, shows "Update undone", and logs an error (which becomes a bug report). After 45 s of running
  fine the .old is deleted.
- What's new window after an update, listing the release notes built into the exe.
- Q/A testers: testers.txt in the GitHub repo lists tester IDs (one per line + optional name). Testers' apps
  also install pre-releases. Players find their ID in the tray menu: "Copy my tester ID".
- Separate publisher: build.sh now also makes CrosshairPublisher.exe (same source, -DPUBLISHER_APP). The
  player exe no longer has any publishing code or Windows' password-decryption functions (no crypt32 import),
  which avoids antivirus "stealer" false alarms. Keep CrosshairPublisher.exe to yourself.
  Publisher: Who gets it = Everyone (GitHub release + Discord post) or Testers only (GitHub pre-release, no
  Discord); publishing a tester build again to Everyone promotes it. "Ping the release role" switch
  (remembered). "Testers..." edits testers.txt on GitHub.
- FPS Boost: asks once before the app first changes Roblox's settings files (and says how to undo it).
  The Max FPS option no longer pauses Roblox's lighting (DFFlagDebugPauseVoxelizer); it's removed from
  installs that had it.
- The settings window shrinks to fit screens that are too short for it (e.g. 1366x768 laptops).

NEW IN 1.11.5
- Removed the FPS counter (added in 1.11.3): it couldn't read the game's frame rate reliably on every PC.
  The fps_counter / fps_counter_corner lines left in settings.ini by 1.11.3-1.11.4 are ignored.


NEW IN 1.11.4 - FPS counter fix
- Fixed: the FPS counter could show "-- FPS" the whole time. It now tries every graphics adapter that shows the
  game's monitor, uses DuplicateOutput1 (works with HDR screens and any DPI mode) before DuplicateOutput, and if
  Windows still refuses (e.g. recorders already using every slot) it falls back to counting the Windows
  compositor's frames (DwmGetCompositionTimingInfo). The reason is written to the log ("fps counter: ...").

NEW IN 1.11.3 - FPS counter
- FPS Boost tab > FPS counter (on/off + corner), also in the tray menu. A small pill in a corner of the game
  window, green / yellow / red by how smooth it is. Shown while a game is in front (Roblox, or any window that
  fills its screen) and hidden while the settings window is open.
- It counts new frames reaching the screen with Windows' Desktop Duplication API (what recorders use) on the
  game's monitor, so it never touches the game (safe with anti-cheat). That's the FPS you see, so it tops out
  at the monitor's refresh rate; Roblox's own Shift+F5 shows its internal render rate.
- Hidden from recordings like the crosshair. Saved as fps_counter / fps_counter_corner in settings.ini.

NEW IN 1.11.2 - Hide from recordings
- The crosshair and the on-screen keybinds card are excluded from screen capture (Windows' WDA_EXCLUDEFROMCAPTURE):
  OBS (display/window capture), SteelSeries Moments, NVIDIA / AMD recording, Discord streams, Snipping Tool and
  Print Screen leave them out, while you still see them. On by default; Effects tab > Hide from recordings.
  Needs Windows 10 version 2004 or newer (on older Windows nothing changes - it would show a black box there,
  so it isn't used). Saved as hide_from_recordings in settings.ini.

NEW IN 1.11.1 - Roblox crash reports
- The app waits for RobloxPlayerBeta.exe to exit (it never reads Roblox's memory). An exit with a crash code
  (0xC0000005, 0xC0000409, DXGI device removed, ...) is analysed: Windows' crash log (Application Error 1000:
  which DLL crashed), the newest Roblox log's error lines (long numbers and IPs replaced with #), graphics
  card + driver date, peak RAM use while playing, free space on C:, programs known to clash with Roblox
  (old FPS unlockers, Cheat Engine, RivaTuner, Medal, Overwolf, ...), the launcher and this app's settings.
- The player gets a tray popup with the most likely cause; clicking it (or tray > "Why did Roblox crash?")
  shows the likely causes and fixes. A "Roblox crash (automatic)" report goes to the bug webhook (pings you)
  if bug reports are on - at most one every 20 minutes per PC. Normal closes and Task Manager kills are ignored.

NEW IN 1.11.0 - Automatic updates + publish from the app
- Automatic updates: the app checks GitHub (UPDATE_REPO in update.h) 20 s after start and every 6 hours.
  A newer release's exe is downloaded to %APPDATA%\CrosshairOverlay\update and checked (it's a Windows
  program, the size matches, and its SHA-256 matches GitHub's) before it can be installed. It installs
  when the player clicks "Restart to update" (General tab, tray menu or the popup) or by itself the next
  time the app starts. Installing renames the running exe to .old, puts the new one in the same place
  with the same name (shortcuts keep working), starts it and deletes the .old.
  General -> Automatic updates turns installing off (it still downloads and tells you).
- The release notes are built into the exe (release-notes.txt -> resource 12).
- Publish a release (developer only): Ctrl+Shift+D in the settings window, or "Publish a release..." in
  the tray menu once set up. Pick any Crosshair Overlay exe (this one by default, or an older/newer build);
  its version and built-in notes are read from that exe (exes from before 1.11.0 use release-notes.txt
  next to them). Notes can be edited. Publish creates the GitHub release with the exe (what players'
  apps update from) and posts to the Discord release channel, pinging RELEASE_PING_ROLE_ID (webhook.h).

NEW IN 1.10.1 - White screen fix
- Fixed: Roblox could get stuck on a white screen after picking "Max" on the FPS Boost tab. "Max" wrote a
  frame-rate cap of 0, which Roblox can read as 0 FPS. The option is gone, and on start the app repairs a 0
  cap left by 1.10.0 (back to the cap you chose, 240 for old "Max", or Roblox's default).
- "Undo all FPS changes" now also resets Roblox's own frame-rate setting to its default (close Roblox first).


NEW IN 1.10.0 - FPS Boost tab (Roblox FPS unlocker + booster)
- Roblox FPS cap: Off / 60 / 75 / 120 / 144 / 165 / 240 / Max. Sets Roblox's own "Maximum Frame Rate"
  setting (FramerateCap in %LOCALAPPDATA%\Roblox\GlobalBasicSettings_NN.xml). Roblox only reads it at start
  and rewrites it when it closes, so if Roblox is open the app waits and sets it the moment Roblox closes,
  and puts it back if Roblox resets it. 240 is Roblox's highest official cap; "Max" asks for no cap, but
  Roblox may still stop at 240. The old DFIntTaskSchedulerTargetFps flag no longer works (Roblox ignores
  flags that aren't on its allowlist), so it isn't used.
- Performance boost: Off / Balanced (no anti-aliasing, no grass) / Max FPS (+ lowest graphics level and
  textures, simpler distant parts, paused lighting re-bake). Only flags on Roblox's official fast-flag
  allowlist, written to ClientSettings\ClientAppSettings.json in each Roblox version folder and in the
  Modifications folder of Bloxstrap / Fishstrap / Voidstrap. Flags already there are kept; turning the
  boost off removes only the ones this app set. Re-applied automatically after Roblox updates.
- Use high-performance graphics card: Windows' per-app GPU choice for RobloxPlayerBeta.exe (laptops with
  two GPUs).
- "Undo all FPS changes" removes the boost flags and GPU choice. The FPS cap stays as Roblox's own setting
  (change it in Roblox's menu). Nothing touches the running game's memory or code.
- Saved in settings.ini as roblox_fps_cap, roblox_boost, roblox_gpu.
- Bug log + reports: the app keeps %APPDATA%\CrosshairOverlay\log.txt (start/exit, errors, crashes).
  After a crash or an error it asks once whether to send bug reports to the developer; if yes, reports are
  sent automatically to the Discord webhook in webhook.h on the next start (General -> Bug reports turns it
  on/off). Every report pings the Discord user in webhook.h (BUG_PING_USER_ID); only that user can be
  pinged, so "@everyone" typed by a player does nothing.
- Report a problem (General tab, or the tray menu): the player picks what's wrong (Crashing / closing,
  Crosshair not showing, FPS Boost not working, Mouse cursor problem, Settings / keybinds, Something else)
  and types what happened; it's sent with the log attached (max once a minute). After a crash, the tray
  balloon "click here to say what you were doing" opens it with "Crashing / closing" picked. A report has the app version, Windows
  version, screen, settings.ini and the log, with the user folder replaced by %USERPROFILE%.
  With an empty webhook.h the button saves bug-report.txt instead.
- Crash lines look like "exe+0x2c6eb". build.sh writes CrosshairOverlay-vX.map next to the exe; keep it
  for each release and look up the function whose address is just below 0x140000000 + that offset.
- New app icon (the crowned red scope); small sizes zoom in on the scope so it stays readable.
- Settings window is 76 px taller to fit the new tab and the bug report row.


NEW IN 1.9.0
- Themes tab (settings -> Themes): Police (default), Criminal, Special Ops, Intel, Chosen Company, Midnight Run, Red Ops (the v1.8 look),
  Tactical, Retro Arcade, Vaporwave, Cyberpunk and Custom (pick your own accent + background).
  The theme changes the settings window, the on-screen keybinds card and the loading screen.
- New crosshairs: X + Dot, Split Circle, Dot Ring, Tri, Star, Pentagon, Line, Plus + Corners,
  and roleplay sights: Shotgun Spread, Holographic (EOTech-style ring + 1 MOA dot) and Cross-Dot.
  Shapes that looked like another one are hidden (Solid Circle, Mil-Dot, Octagon, Reticle, Taser);
  saved settings, profiles and keybinds that used them switch to the look-alike.
- Chosen Company theme: the loading screen uses cc_bg.jpg (your screenshot, built into the exe)
  as its background, with the unit's helmet quote typed under the title.
- Midnight Run theme (fully animated): the settings window plays the Charger scene live behind
  frosted-glass cards (camera drift, breathing taillights, brake taps, exhaust smoke, roof glint,
  rain, passing headlights, backfire pops, wet-road reflections, drifting dust),
  and the loading screen animates it too (push-in, taillights power on, speedometer, brake flash).
  Animation only runs while the settings window is open with this theme.
- Criminal theme intro: climb the crew ranks (Prospect -> Kingpin) or raise your wanted level;
  pick one on the Themes tab.
- New animated loading screen, different for every theme. "Preview loading screen" on the
  Themes tab plays it any time. General -> Loading screen still turns it off.
- The theme is saved in %APPDATA%\CrosshairOverlay\settings.ini (theme, theme_accent, theme_bg).

- Loading music (General tab): pick a song file on your PC (mp3, wav, wma, m4a) and the second it
  should start from; it plays during the loading screen and fades out after. The song stays on your
  PC - it is not built into the app.
- Fixed: Roblox's own mouse could stay invisible after closing the app (mostly with Bloxstrap,
  Fishstrap or Voidstrap). The app no longer saves a blank cursor as the "original", and on start /
  exit it repairs cursor files an older version left blank (from a clean copy in any Roblox install,
  or by removing them so Roblox restores them). Restart Roblox once afterwards.

BUILD
- Linux: install mingw-w64, run ./build.sh
- Windows (MSYS2 MinGW64): same two commands in build.sh with windres/gcc instead of the
  x86_64-w64-mingw32- names.
- Add -DCH_TEST (EXTRA="-DCH_TEST" ./build.sh) for the test hooks (CH_TAB, CH_THEME,
  CH_SPLASH_DUMP) used to screenshot the app; leave it off for release builds.

PUBLISHING A RELEASE (only you)
- Edit release-notes.txt (one short change per line, what players see), add the same lines at the top of
  changelog.txt, bump version.h, run build.sh.
- Open CrosshairPublisher.exe (keep it next to the new CrosshairOverlay.exe; it picks the newest one).
- Pick Who gets it: Testers only first, check it with your testers, then publish the same exe to Everyone.
- Ping switch: ping the release role in Discord, or post quietly.
- First time: paste the Discord release webhook and a GitHub token. They're saved encrypted for your Windows
  account only (%APPDATA%\CrosshairOverlay-Publisher) and are never in either exe.
- GitHub token: github.com -> Settings -> Developer settings -> Fine-grained tokens: only the releases repo,
  "Contents: Read and write".
- Testers...: add tester IDs (players get theirs from the tray menu > Copy my tester ID).

PRIVACY / WEBHOOK
- webhook.h holds the Discord webhook URL. Don't share the source zip publicly with the URL in it (anyone
  could post to the channel); blank it first. If it ever gets spammed, delete the webhook in Discord, make
  a new one, paste it in and rebuild.

SIGNING (removes "Unknown publisher")
- See sign-windows.ps1. Needs a code-signing certificate in your name: Azure Artifact
  Signing (~$10/month, individuals in the US/Canada) or an OV certificate from a CA.
