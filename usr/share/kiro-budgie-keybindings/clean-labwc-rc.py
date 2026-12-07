#!/usr/bin/env python3
"""Fix the lines labwc rejects in Budgie's default labwc rc.xml, so new users get no red config-error bar."""
import re
import sys

RC = "/usr/share/budgie-desktop/labwc/rc.xml"

# budgie-desktop 10.10.2's default makes labwc log 110 errors and show "Config errors detected" at every login
# (picard desktop test, 2026-12-07). Every <keybind bridge="..."> must stay: Budgie's labwc bridge only fills in
# the key of an entry that exists (volume, mic and others ship as key="undefined" placeholders), so removing one
# leaves that key unbound. The placeholders get a key no keyboard sends instead.
FIXES = [
    (r'key="undefined"', 'key="XF86Launch9"'),
    (r'<action name="" command="" />', '<action name="None" />'),
    (r'(key="[^"]*?)Above_Tab"', r'\1grave"'),
    (r'(maximize-horizontally"[^>]*>\s*<action name="Maximize") direction="right"', r'\1 direction="horizontal"'),
    (r'(maximize-vertically"[^>]*>\s*<action name="Maximize") direction="left"', r'\1 direction="vertical"'),
    (r"<layout>:([^<:]*):</layout>", r"<layout>icon:\1</layout>"),
    (r'<windowSwitcher style="([^"]*)"[^>]*/>', r'<windowSwitcher><osd style="\1" /></windowSwitcher>'),
    (r"\s*<tapButtonMap>default</tapButtonMap>", ""),
]


def main():
    try:
        with open(RC, encoding="utf-8") as f:
            old = f.read()
    except OSError:
        return 0
    new = old
    for pattern, repl in FIXES:
        new = re.sub(pattern, repl, new, flags=re.DOTALL)
    if new != old:
        with open(RC, "w", encoding="utf-8") as f:
            f.write(new)
    return 0


if __name__ == "__main__":
    sys.exit(main())
