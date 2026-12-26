"""Generate the dconf keyfile and both keybindings.txt copies for kiro-budgie-keybindings.

Run from the repo root: python3 generate-keys.py
"""
import sys

LOCK = ("dbus-send --type=method_call --dest=org.buddiesofbudgie.BudgieScreenlock "
        "/org/buddiesofbudgie/Screenlock org.buddiesofbudgie.BudgieScreenlock.Lock")
# section, label, command, binding
KEYS = [
    (1, "Terminal", "alacritty", "<Super>Return"),
    (1, "Terminal", "alacritty", "<Super>t"),
    (1, "Terminal", "alacritty", "<Primary><Alt>Return"),
    (1, "Terminal", "alacritty", "<Primary><Alt>t"),
    (1, "File manager", "thunar", "<Super><Shift>Return"),
    (1, "File manager", "thunar", "<Super><Shift>f"),
    (1, "File manager", "thunar", "<Super>F8"),
    (1, "Browser (Vivaldi)", "vivaldi-stable", "<Super><Shift>b"),
    (1, "Editor (VS Code)", "code", "<Super><Shift>n"),
    (1, "Editor (VS Code)", "code", "<Super>e"),
    (1, "Editor (VS Code)", "code", "<Super>F2"),
    (1, "Spotify", "spotify", "<Super><Shift>m"),
    (1, "Spotify", "spotify", "<Super>F10"),
    (1, "Inkscape", "inkscape", "<Super>F3"),
    (1, "GIMP", "gimp", "<Super>F4"),
    (1, "Meld", "meld", "<Super>F5"),
    (1, "VLC", "vlc", "<Super>F6"),
    (1, "VirtualBox", "virtualbox", "<Super>F7"),
    (1, "Virt-manager", "virt-manager", "<Super>F9"),
    (1, "Vivaldi", "vivaldi-stable", "<Primary><Alt>v"),
    (1, "Firefox", "firefox", "<Primary><Alt>f"),
    (1, "Brave", "brave --password-store=basic", "<Primary><Alt>b"),
    (1, "Chromium", "chromium -no-default-browser-check", "<Primary><Alt>c"),
    (1, "Chromium", "chromium -no-default-browser-check", "<Primary><Alt>g"),
    (1, "Opera", "opera", "<Primary><Alt>o"),
    (1, "OBS Studio", "obs", "<Primary><Alt>d"),
    (1, "btop (system monitor)", "alacritty -e btop", "<Primary><Alt>End"),
    (1, "Task manager", "xfce4-taskmanager", "<Primary><Shift>Escape"),
    (1, "ArchLinux Tweak Tool", "archlinux-tweak-tool", "<Primary><Alt>e"),
    (1, "Alacritty Tweak Tool", "alacritty-tweak-tool", "<Primary><Alt>a"),
    (1, "Fish Tweak Tool", "fish-tweak-tool", "<Primary><Alt>s"),
    (1, "Fastfetch Tweak Tool", "fastfetch-tweak-tool", "<Primary><Alt>z"),
    (1, "Pamac", "pamac-manager", "<Primary><Alt>p"),
    (1, "Kiro ISO Builder", "kiro-iso-builder", "<Primary><Alt>i"),
    (1, "Mintstick (ISO writer)", "mintstick -m iso", "<Primary><Alt>m"),
    (1, "AI agent (claude)", "alacritty -e claude", "<Super><Primary><Shift>a"),
    (1, "Terminal", "alacritty", "<Super>KP_Enter"),
    (1, "File manager", "thunar", "<Super><Shift>KP_Enter"),
    (1, "Terminal", "alacritty", "F12"),
    (1, "Alacritty Tweak Tool", "alacritty-tweak-tool", "<Primary><Alt>q"),
    (1, "Fastfetch Tweak Tool", "fastfetch-tweak-tool", "<Primary><Alt>w"),
    (1, "Mintstick (ISO writer)", "mintstick -m iso", "<Primary><Alt>comma"),
    (1, "Screenshot (gnome-screenshot)", "gnome-screenshot -i", "<Primary><Shift>Print"),
    (1, "Screenshot (flameshot)", "flameshot gui", "<Super><Primary>Print"),
    (6, "Pavucontrol", "pavucontrol", "<Primary><Alt>u"),
    (6, "Pavucontrol", "pavucontrol", "<Super><Primary>a"),
    (6, "Variety next wallpaper", "variety -n", "<Super><Alt>n"),
    (6, "Variety previous wallpaper", "variety -p", "<Super><Alt>p"),
    (6, "Variety favorite wallpaper", "variety -f", "<Super><Alt>f"),
    # alt + n / p / f / t as on ohmychadwm
    (6, "Variety next wallpaper", "variety -n", "<Alt>n"),
    (6, "Variety previous wallpaper", "variety -p", "<Alt>p"),
    (6, "Variety favorite wallpaper", "variety -f", "<Alt>f"),
    (6, "Variety trash wallpaper", "variety -t", "<Alt>t"),
    (6, "Pavucontrol", "pavucontrol", "<Super>v"),
    (6, "Variety previous wallpaper", "variety -p", "<Alt>Left"),
    (6, "Variety next wallpaper", "variety -n", "<Alt>Right"),
    (6, "Variety pause / resume", "variety --toggle-pause", "<Alt>Up"),
    (6, "Variety resume", "variety --resume", "<Alt>Down"),
    (6, "Variety wallpaper selector", "variety --selector", "<Super><Primary>space"),
    (8, "Lock screen", LOCK, "<Super><Primary>l"),
    (8, "Logout menu", "archlinux-logout", "<Super>x"),
    (8, "Logout menu", "archlinux-logout", "<Primary><Alt>k"),
    (8, "Logout settings", "archlinux-logout --settings", "<Primary><Alt>l"),
    (8, "Show keybindings", "kiro-keybindings", "<Super><Primary>s"),
    (8, "Show keybindings", "kiro-keybindings", "<Super>k"),
    # the same key on every Kiro desktop (Erik, 2026-12-20); opens Premium when installed
    (1, "Gaming Tweak Tool", "gaming-tweak-tool", "<Super><Primary><Shift>g"),
    (1, "Virtual Machine Tweak Tool", "virtual-machine-tweak-tool", "<Super><Primary><Shift>v"),
]
BASE = "/org/buddiesofbudgie/settings-daemon/plugins/media-keys/custom-keybindings/"
SECTIONS = {1: "1. Applications & Launchers", 6: "6. Multimedia & Hardware", 8: "8. System & Session"}


def human(b):
    out = b.replace("<Super>", "super + ").replace("<Primary>", "ctrl + ").replace("<Alt>", "alt + ")
    return out.replace("<Shift>", "shift + ")


def keyfile():
    ids = [f"custom-kiro-{i:02d}" for i in range(1, len(KEYS) + 1)]
    lines = ["# kiro-budgie-keybindings: Kiro keys as Budgie custom shortcuts (system defaults).",
             "# Generated from one list with keybindings.txt; a shortcut the user changes in Budgie",
             "# Settings is stored in the user's own dconf and wins over these.",
             "[org/buddiesofbudgie/settings-daemon/plugins/media-keys]",
             "custom-keybindings=[" + ", ".join(f"'{BASE}{i}/'" for i in ids) + "]",
             "# Budgie's own ctrl + alt + t runs xdg-terminal-exec, which Kiro does not install: off, the Kiro key",
             "# opens alacritty instead",
             "terminal=@as []", ""]
    lines += ["# close window: the desktop's own alt + F4 plus the Kiro super + q / super + shift + q",
              "[org/gnome/desktop/wm/keybindings]", "close=['<Alt>F4', '<Super>q', '<Super><Shift>q']", ""]
    lines += ["# desktop icons: upstream ships them off, so the live ISO's Install launcher would not show; its",
              "# 'Open in terminal' defaults to gnome-terminal, which Kiro does not install",
              "[org/buddiesofbudgie/budgie-desktop-view]", "show=true", "terminal='alacritty'", ""]
    for i, (_, label, cmd, bind) in zip(ids, KEYS):
        lines += [f"[{BASE[1:]}{i}]", f"name='Kiro: {label}'", f"command='{cmd}'", f"binding='{bind}'", ""]
    return "\n".join(lines)


def sheet():
    out = ["#" * 79, "#  KEYBINDINGS — Budgie",
           "#  Source: /etc/dconf/db/local.d/50-kiro-budgie-keybindings (kiro-budgie-keybindings)",
           "#  Generated: 2026.12.06",
           "#  Kiro keys added as Budgie custom shortcuts. Budgie's own keys are listed at the end.",
           "#  Changed yours in Budgie Settings > Keyboard? Edit this file to match.", "#" * 79, ""]
    for sec, title in SECTIONS.items():
        out.append(f"── {title} " + "─" * (77 - len(title) - 4))
        for s, label, _, bind in KEYS:
            if s == sec:
                out.append(f"  {human(bind):<26}{label}")
        out.append("")
        if sec == 1:
            out += ["── 2. Window Management " + "─" * 54,
                    "  super + q                 close window",
                    "  super + shift + q         close window",
                    "  alt + F4                  close window", ""]
    out += ["── 9. Budgie's own keys (unchanged) " + "─" * 42,
            "  super                     Budgie menu",
            "  super + l                 lock screen",
            "  super + d                 show desktop",
            "  super + h                 minimize window",
            "  super + Up                maximize window",
            "  super + a / n / c         Raven / notifications / clear notifications",
            "  super + Tab               switch applications",
            "  super + space             switch keyboard layout",
            "  ctrl + alt + Delete       log out",
            "  alt + F2                  run dialog",
            "  alt + F4                  close window",
            "  Print / ctrl + Print      screenshot full / region",
            "  volume / mute / mic keys  Budgie's media keys", ""]
    return "\n".join(out)


bindings = [k[3] for k in KEYS]
dups = {b for b in bindings if bindings.count(b) > 1}
if dups:
    sys.exit(f"duplicate bindings: {dups}")
with open("etc/dconf/db/local.d/50-kiro-budgie-keybindings", "w", encoding="utf-8") as f:
    f.write(keyfile())
for path in ("usr/share/kiro-budgie-keybindings/keybindings.txt", "etc/skel/.config/budgie-desktop/keybindings.txt"):
    with open(path, "w", encoding="utf-8") as f:
        f.write(sheet())
# id, section header, sheet line, for kiro-new-keys.py (adds new keys to users whose list or sheet predates them)
with open("usr/share/kiro-budgie-keybindings/keys.list", "w", encoding="utf-8") as f:
    f.writelines(f"custom-kiro-{n:02d}\t── {s}.\t  {human(bind):<26}{label}\n"
                 for n, (s, label, _, bind) in enumerate(KEYS, 1))
print(len(KEYS), "keys")
