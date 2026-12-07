#!/usr/bin/env python3
"""Remove the lines labwc rejects from Budgie's default labwc rc.xml, so new users get no red config-error bar."""
import re
import sys

RC = "/usr/share/budgie-desktop/labwc/rc.xml"

# budgie-desktop 10.10.2 ships 37 unbound keys as key="undefined" plus 14 with an empty action: labwc logs 110
# errors and shows "Config errors detected" at every login (picard desktop test, 2026-12-07). The labwc bridge adds
# every key the user binds by itself, so the unbound entries are not needed.
FIXES = [
    (r'\s*<keybind [^>]*key="undefined">.*?</keybind>', ""),
    (r'\s*<keybind [^>]*>\s*<action name="[^"]*" command="" />\s*</keybind>', ""),
    (r'(key="[^"]*?)Above_Tab"', r'\1grave"'),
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
