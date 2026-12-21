# CLAUDE.md — kiro-budgie-keybindings

The Kiro keys for Budgie (Budgie 10.10, Wayland, labwc). User-facing description: [README.md](./README.md).
Sibling of `kiro-plasma-keybindings`; MATE, Cinnamon and GNOME packages are planned the same way (Kiro-HQ MASTER_TODO).

## How it works
- Budgie's `/usr/lib/budgie-desktop/labwc_bridge.py` turns gsettings into `~/.config/budgie-desktop/labwc/rc.xml`.
  Custom shortcuts: `org.buddiesofbudgie.settings-daemon.plugins.media-keys custom-keybindings` (list of paths) +
  the relocatable `...custom-keybinding` schema (`name`, `command`, `binding`).
- Delivered as system dconf defaults: `/etc/dconf/db/local.d/50-kiro-budgie-keybindings`, read through the Kiro
  dconf profile (`/etc/dconf/profile/user`: `system-db:local`), compiled by pacman's `dconf-update.hook`.

- **New keys after an update** (`kiro-new-keys.py`, autostart, every login; the same code in the Cinnamon, Budgie,
  GNOME and MATE packages, only the constants at the top differ): the desktop writes the whole custom-keybindings list to the
  user's dconf on the first change, which hides later keys; the script adds keys new since the last login to that list
  and puts missing lines into `~/.config/budgie-desktop/keybindings.txt` (the overview app reads that copy first).
  State in `~/.local/state/kiro-budgie-keybindings/seen`. Its data, `keys.list`, comes from `generate-keys.py`.

## Do not change
- **Key IDs `custom-kiro-NN`, fixed width.** The bridge only updates/removes custom keys whose ID contains
  "custom", and it matches IDs as substrings (`custom-kiro-1` would match `custom-kiro-10`).
- **Edit `generate-keys.py`, never the generated files.** It writes the dconf file and both `keybindings.txt`
  copies and refuses duplicates. Then `ruff check generate-keys.py`.
- **Only keys Budgie leaves free.** Budgie's own list: generate it from a user's labwc `rc.xml` (`key="..."`) and
  check before adding a key. super + F1 is Budgie's help key.
- Wallpaper keys: super + alt + n/p/f plus plain alt + n/p/f/t as on ohmychadwm (Erik, 2026-12-09).

## Build
Recipe `~/KIRO-PKG-BUILD-APPS/kiro-budgie-keybindings`, flow `flow-kiro-budgie-keybindings`, nemesis_repo.
Erik runs the flow.
