# kiro-budgie-keybindings

The Kiro keyboard shortcuts for the **Budgie** desktop: the same keys the Kiro tiling window managers use
(ohmychadwm is the master), added where Budgie leaves them free.

## What it ships

| Path | What |
|---|---|
| `/etc/dconf/db/local.d/50-kiro-budgie-keybindings` | 46 Budgie custom shortcuts as system defaults, plus super + q / super + shift + q to close a window |
| `/etc/skel/.config/budgie-desktop/keybindings.txt` | the key sheet for new users |
| `/usr/share/kiro-budgie-keybindings/keybindings.txt` | the same sheet, for users who already exist |
| `/etc/xdg/autostart/kiro-budgie-new-keys.desktop` + `/usr/share/kiro-budgie-keybindings/kiro-new-keys.py` | at login, adds keys that are new in an update to a user's own key list and key sheet |

Highlights: `super + Return` / `ctrl + alt + t` terminal (alacritty), `super + q` close window, `super + shift + f` file manager, `ctrl + alt + v/f/b/c/o` browsers,
`ctrl + alt + e` ArchLinux Tweak Tool, `alt + n` / `super + alt + n` next wallpaper, `super + ctrl + l` lock,
`super + x` logout menu, `super + ctrl + s` / `super + k` the key sheet. The full list is in
[keybindings.txt](usr/share/kiro-budgie-keybindings/keybindings.txt).

## How it works

Budgie 10.10 runs on labwc. Budgie's own bridge (`labwc_bridge.py`) turns its custom shortcuts
(`org.buddiesofbudgie.settings-daemon.plugins.media-keys`) into labwc keybinds. This package sets those custom
shortcuts as **system dconf defaults**, so:

- new and existing users get the keys at their next login;
- a shortcut a user changes or removes in Budgie Settings > Keyboard is stored in their own dconf and wins;
- Budgie's own keys (super menu, super + l, super + d, ctrl + alt + t, Print, the media keys, ...) are untouched.

pacman's `dconf-update` hook compiles the file on install and removal. The dconf profile that reads
`/etc/dconf/db/local` (`system-db:local`) is part of every Kiro install.

It also hides the bare "labwc" entry in the login screen. budgie-desktop pulls in labwc, which adds that
session; on its own it opens labwc without any Kiro config, a partial desktop. Budgie uses labwc inside its own
session, and the full Kiro labwc desktop comes with kiro-labwc as "Kiro labwc".

Once a user changes one shortcut in Keyboard settings, Budgie keeps its own copy of the whole list, and keys added in
a later update would not show up for that user. A small script that runs at login adds those new keys to the
user's list and to their `~/.config/budgie-desktop/keybindings.txt`. It remembers which keys it already added, so a Kiro
key you removed stays removed.

## Install

```bash
sudo pacman -S kiro-budgie-keybindings
```

ArchLinux Tweak Tool installs it with the Budgie desktop.

## Changing the keys

Edit the list in `generate-keys.py` and run `python3 generate-keys.py` from the repo root: it writes `keys.list` (for
the login script), the dconf
file and both `keybindings.txt` copies, and stops on a duplicate key.

<!-- KIRO-FUNDING-FOOTER:START — managed by Kiro-HQ/cascade-readme-footer.sh -->
## Help fund Kiro

Everything I build here stays free and open — always. If Kiro or any of these
tools have ever saved you time or taught you something, a small monthly
contribution helps keep the work going. Donations target break-even, nothing
more — the core always stays free for everyone.

- GitHub Sponsors: https://github.com/sponsors/erikdubois
- Patreon: https://www.patreon.com/c/kiroproject
- YouTube memberships: https://www.youtube.com/@ErikDubois/join
- Ko-fi: https://ko-fi.com/erikdubois
- PayPal: https://www.paypal.me/erikdubois
<!-- KIRO-FUNDING-FOOTER:END -->
