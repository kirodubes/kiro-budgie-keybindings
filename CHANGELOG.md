# Changelog

All notable changes to **kiro-budgie-keybindings** are documented here. Dates are `YYYY.MM.DD`, newest first.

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
