# Changelog

All notable changes to **kiro-budgie-keybindings** are documented here. Dates are `YYYY.MM.DD`, newest first.

## 2026.12.26

### Super + Ctrl + Shift + V: Virtual Machine Tweak Tool

- **What Changed:** Super + Ctrl + Shift + V opens the Virtual Machine Tweak Tool (Erik), next to G for the Gaming Tweak Tool, the same key on every Kiro
  desktop. With Virtual Machine Tweak Tool Premium installed it opens Premium.
- **Technical Details:** the key was free here. New users get it; existing users keep their own configuration.
- **Files Modified:** `50-kiro-budgie-keybindings`, `keybindings.txt`, `generate-keys.py`, `keybindings.txt`, `keys.list`, `CHANGELOG.md`

## 2026.12.21

### What Changed
- **New keys now reach existing users.** Once a user changes one shortcut in Keyboard settings, Budgie keeps its
  own copy of the key list, and that copy hides every key added later (Super+Ctrl+Shift+G, Gaming Tweak Tool). The
  keybindings overview (Super+Ctrl+S) missed new keys too: it reads the user's `~/.config/budgie-desktop/keybindings.txt`, copied
  from skel when the user was made. A login script now adds keys that are new since the last login to both. A Kiro
  key the user removed stays removed.

### Technical Details
- `kiro-new-keys.py`, started by `/etc/xdg/autostart/kiro-budgie-new-keys.desktop`: the same code as in
  kiro-cinnamon-keybindings, with this package's dconf path and sheet path at the top.
  First run: every id up to the highest `custom-kiro-<N>` in the user's list counts as offered (a gap is a key the user
  removed); ids it has offered go to `~/.local/state/kiro-budgie-keybindings/seen`. Each line goes at the end of its own section.
- `generate-keys.py` also writes `usr/share/kiro-budgie-keybindings/keys.list` (id, section header, sheet line).
- Tested on riker with a copy of the script: a list without the last two keys plus a user key gets them back, a second run
  changes nothing, a removed key is not added back; an old sheet (before Super+Ctrl+Shift+G) and a sheet without
  every line outside section 1 both came out equal to the shipped sheet.

### Files Modified
- `generate-keys.py`, `README.md`, `CLAUDE.md`, `CHANGELOG.md`
- New: `usr/share/kiro-budgie-keybindings/kiro-new-keys.py`, `usr/share/kiro-budgie-keybindings/keys.list`,
  `etc/xdg/autostart/kiro-budgie-new-keys.desktop`

## 2026.12.20

### What Changed
- **Super+Ctrl+Shift+G opens Gaming Tweak Tool**, the same key as on every other Kiro desktop (new last entry in generate-keys.py, outputs regenerated).

### Technical Details
- One new last entry in `generate-keys.py`; generated key files and keybindings.txt regenerated.

### Files Modified
- `generate-keys.py` and its generated outputs

## 2026.12.09

### What Changed
- **alt + f / alt + t: favourite / trash wallpaper**, as on ohmychadwm (Erik). Before, alt + f and alt + t were
  left unbound for app File/Tools menus. That was Claude's own call, never Erik's, and ohmychadwm and XFCE bind both.
- **Desktop icons are on.** Budgie ships `budgie-desktop-view` with its icons switched off, so the live ISO's
  "Install kiro" launcher in `~/Desktop` never showed and users had to find Calamares in the menu. Kiro now turns
  them on, and "open in terminal" on the desktop uses alacritty instead of gnome-terminal, which Kiro does not
  install. Verified on the v26.12.09 Budgie ISO in VirtualBox: with `show=true` the Calamares icon appears.
- **The rest of ohmychadwm's keys where the desktop leaves them free** (Erik): super + KP_Enter terminal, super +
  shift + KP_Enter file manager, F12 terminal, ctrl + alt + q / w / comma (second keys for Alacritty Tweak Tool,
  Fastfetch Tweak Tool, Mintstick), ctrl + alt + k logout menu, super + ctrl + Print flameshot, alt + Left / Right
  previous / next wallpaper, alt + Up / Down pause / resume Variety, super + ctrl + space Variety selector, ctrl +
  shift + Print gnome-screenshot, super + v pavucontrol. Left out because the desktop uses them: ctrl + Print
  (Budgie's own screenshot key).
  Not taken over: the pywal (alt + shift) keys and kiro-powermenu (Erik). Checked against the desktop's own schemas
  (Arch package defaults). xkill is left out too: Budgie runs on Wayland (Erik).

### Technical Details
- `generate-keys.py` writes `[org/buddiesofbudgie/budgie-desktop-view] show=true, terminal='alacritty'` into the
  dconf defaults file. A user who turns the icons off in Budgie Settings keeps that choice (user dconf wins).
- The file manager the keys launch (thunar) is installed by the ISO's budgie edition block and by ATT's Budgie
  list, not by this package.
- alt + f / alt + t: two rows added after alt + n / alt + p; dconf file and both keybindings.txt regenerated.

### Files Modified
- `generate-keys.py`
- `etc/dconf/db/local.d/50-kiro-budgie-keybindings` (generated)
- both `keybindings.txt` copies, `CLAUDE.md`

## 2026.12.08

### What Changed
- **No more half-working "labwc" session after installing Budgie.** budgie-desktop depends on labwc, and labwc adds
  a "labwc" entry to the login screen's session list. Picked there, it opens bare labwc without any Kiro config.
  A pacman hook now hides that entry. Budgie uses labwc inside its own session, and the full Kiro labwc desktop is
  "Kiro labwc" from kiro-labwc.

### Technical Details
- `usr/share/libalpm/hooks/kiro-budgie-hide-labwc-session.hook` (targets labwc and this package, so it also runs
  when labwc was installed first) appends `NoDisplay=true` to `/usr/share/wayland-sessions/labwc.desktop`, which
  SDDM skips. Same line kiro-labwc's own hook adds; both check for it first, so it is never doubled. A labwc
  upgrade restores the file and the hook hides it again.

### Files Modified
- `usr/share/libalpm/hooks/kiro-budgie-hide-labwc-session.hook` (new)
- `README.md`

## 2026.12.07

### What Changed
- **No more red "Config errors detected" bar at Budgie login (for new users).** budgie-desktop 10.10.2's default
  labwc config holds lines labwc rejects (110 errors at startup). A pacman hook now fixes them after every
  budgie-desktop install or upgrade; Budgie copies that file for each new user, so new users start without the bar.
  Existing users keep their own copy in `~/.config/budgie-desktop/labwc/rc.xml`.

### Technical Details
- `usr/share/libalpm/hooks/kiro-budgie-labwc-clean.hook` (targets budgie-desktop and this package) runs
  `usr/share/kiro-budgie-keybindings/clean-labwc-rc.py` on `/usr/share/budgie-desktop/labwc/rc.xml`:
  `key="undefined"` → `key="XF86Launch9"` (a key no keyboard sends), empty actions → `<action name="None" />`,
  `Above_Tab` → `grave`, Maximize `direction="right"/"left"` → `horizontal`/`vertical`, `<layout>:…:</layout>` →
  `icon:…`, deprecated `windowSwitcher` attributes → `<osd style>`, drops `tapButtonMap default`. Idempotent.
- **Every `<keybind bridge=...>` stays.** Budgie's labwc bridge only fills in the key of an entry that exists:
  volume and mic ship as `key="undefined"` placeholders. The first build (26.12-06) removed the placeholders, and a
  new user's volume and mic keys stayed unbound (picard run 0649); fixed the same day.
- Tested on picard: headless labwc logs 0 errors (110 before); a fresh user's Budgie login has no red bar and
  volume, mic and Alt+N pass (run 0709). A user with the old copy still has the bar.

### Files Modified
- `usr/share/libalpm/hooks/kiro-budgie-labwc-clean.hook` (new)
- `usr/share/kiro-budgie-keybindings/clean-labwc-rc.py` (new)

## 2026.12.06

### What Changed
- **alt + n / alt + p: next / previous wallpaper**, as on ohmychadwm, next to super + alt + n/p (Erik). alt + f and
  alt + t stay free: they open the File and Tools menus in apps.
- **ctrl + alt + t opens alacritty.** Budgie's own ctrl + alt + t ran `xdg-terminal-exec`, which Kiro does not
  install, so the key did nothing; it is switched off and the Kiro key takes over (Erik: alacritty everywhere).
- **super + q and super + shift + q close the window** (as on the Kiro tiling window managers); alt + F4 stays.
- Initial package: the Kiro keys for Budgie. 45 custom shortcuts from the ohmychadwm master set where Budgie leaves
  the key free: terminal, file manager, browsers, editors, tweak tools, pavucontrol, wallpaper keys, lock, logout
  menu, key sheet. Budgie's own keys stay as they are; super + F1 (Budgie help) is left to Budgie.

### Technical Details
- `terminal=@as []` in `org/buddiesofbudgie/settings-daemon/plugins/media-keys` turns Budgie's terminal key off; the
  bridge writes it as `undefined`. Close: `org/gnome/desktop/wm/keybindings close` = alt + F4, super + q,
  super + shift + q (the bridge writes every binding of the list). Tested on a Belgian-layout box: both work.
- Budgie custom shortcuts live on a relocatable gsettings path, which a gschema override cannot set, so they ship
  as system dconf defaults in `/etc/dconf/db/local.d/`; a user's own change wins. Budgie's `labwc_bridge.py` turns
  them into labwc keybinds live.
- The key IDs are `custom-kiro-NN`: the bridge only updates or removes custom keys whose ID contains "custom", and
  it matches IDs as substrings, so the numbers have a fixed width.
- Wallpaper keys use super + alt + n/p/f, as kiro-plasma-keybindings does on a full desktop: plain alt + f would
  take the File menu key away from every app.
- Lock runs Budgie's own screen locker over D-Bus (the command Budgie's super + l uses).
- `generate-keys.py` writes the dconf file and both `keybindings.txt` copies from one list.
- Budgie's own keys are section 9 of the sheet: kiro-keybindings only reads numbered `── N. Title ──` headers.

### Files Modified
- `etc/dconf/db/local.d/50-kiro-budgie-keybindings`, `etc/skel/.config/budgie-desktop/keybindings.txt`,
  `usr/share/kiro-budgie-keybindings/keybindings.txt`, `generate-keys.py`, README.md, CLAUDE.md, scaffold
