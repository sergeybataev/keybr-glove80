#!/usr/bin/env python3
"""
Generate MoErgo Glove80 geometry and Glorious Engrammer v52 layouts/layers
for keybr.com from sunaku/glove80-keymaps v52 keymap.json.
"""

from __future__ import annotations

import json
import sys
import urllib.request
from pathlib import Path
from typing import Any

KEYMAP_URL = "https://raw.githubusercontent.com/sunaku/glove80-keymaps/v52/keymap.json"

# Exact physical geometry of all 80 Glove80 keys (ZMK index 0..79)
# Coordinates taken from Sunaku's KLE diagrams shifted by (-1, -1) so origin is (0, 0).
# Columns (left):  C6=0, C5=1, C4=2, C3=3, C2=4, C1=5
# Columns (right): C1=13.25, C2=14.25, C3=15.25, C4=16.25, C5=17.25, C6=18.25
# Columnar vertical stagger: C6/C5 = +0.5u lower than C4/C3/C2/C1.
GLOVE80_KEYS: list[dict[str, Any]] = [
    # Row 1 (F-row): 0..9
    {"idx": 0,  "id": "GloveL1C6",    "x": 0.00,  "y": 0.50, "zones": ["pinky", "left", "digit"]},
    {"idx": 1,  "id": "GloveL1C5",    "x": 1.00,  "y": 0.50, "zones": ["pinky", "left", "digit"]},
    {"idx": 2,  "id": "GloveL1C4",    "x": 2.00,  "y": 0.00, "zones": ["ring", "left", "digit"]},
    {"idx": 3,  "id": "GloveL1C3",    "x": 3.00,  "y": 0.00, "zones": ["middle", "left", "digit"]},
    {"idx": 4,  "id": "GloveL1C2",    "x": 4.00,  "y": 0.00, "zones": ["leftIndex", "left", "digit"]},
    {"idx": 5,  "id": "GloveR1C2",    "x": 14.25, "y": 0.00, "zones": ["rightIndex", "right", "digit"]},
    {"idx": 6,  "id": "GloveR1C3",    "x": 15.25, "y": 0.00, "zones": ["middle", "right", "digit"]},
    {"idx": 7,  "id": "GloveR1C4",    "x": 16.25, "y": 0.00, "zones": ["ring", "right", "digit"]},
    {"idx": 8,  "id": "GloveR1C5",    "x": 17.25, "y": 0.50, "zones": ["pinky", "right", "digit"]},
    {"idx": 9,  "id": "GloveR1C6",    "x": 18.25, "y": 0.50, "zones": ["pinky", "right", "digit"]},

    # Row 2 (Number row): 10..21
    {"idx": 10, "id": "GloveL2C6",    "x": 0.00,  "y": 1.50, "zones": ["pinky", "left", "digit"]},
    {"idx": 11, "id": "Digit1",       "x": 1.00,  "y": 1.50, "zones": ["pinky", "left", "digit"]},
    {"idx": 12, "id": "Digit2",       "x": 2.00,  "y": 1.00, "zones": ["ring", "left", "digit"]},
    {"idx": 13, "id": "Digit3",       "x": 3.00,  "y": 1.00, "zones": ["middle", "left", "digit"]},
    {"idx": 14, "id": "Digit4",       "x": 4.00,  "y": 1.00, "zones": ["leftIndex", "left", "digit"]},
    {"idx": 15, "id": "Digit5",       "x": 5.00,  "y": 1.00, "zones": ["leftIndex", "left", "digit"]},
    {"idx": 16, "id": "Digit6",       "x": 13.25, "y": 1.00, "zones": ["rightIndex", "right", "digit"]},
    {"idx": 17, "id": "Digit7",       "x": 14.25, "y": 1.00, "zones": ["rightIndex", "right", "digit"]},
    {"idx": 18, "id": "Digit8",       "x": 15.25, "y": 1.00, "zones": ["middle", "right", "digit"]},
    {"idx": 19, "id": "Digit9",       "x": 16.25, "y": 1.00, "zones": ["ring", "right", "digit"]},
    {"idx": 20, "id": "Digit0",       "x": 17.25, "y": 1.50, "zones": ["pinky", "right", "digit"]},
    {"idx": 21, "id": "GloveR2C6",    "x": 18.25, "y": 1.50, "zones": ["pinky", "right", "digit"]},

    # Row 3 (Top row): 22..33
    {"idx": 22, "id": "GloveL3C6",    "x": 0.00,  "y": 2.50, "zones": ["pinky", "left", "top"]},
    {"idx": 23, "id": "KeyQ",         "x": 1.00,  "y": 2.50, "zones": ["pinky", "left", "top"]},
    {"idx": 24, "id": "KeyW",         "x": 2.00,  "y": 2.00, "zones": ["ring", "left", "top"]},
    {"idx": 25, "id": "KeyE",         "x": 3.00,  "y": 2.00, "zones": ["middle", "left", "top"]},
    {"idx": 26, "id": "KeyR",         "x": 4.00,  "y": 2.00, "zones": ["leftIndex", "left", "top"]},
    {"idx": 27, "id": "KeyT",         "x": 5.00,  "y": 2.00, "zones": ["leftIndex", "left", "top"]},
    {"idx": 28, "id": "KeyY",         "x": 13.25, "y": 2.00, "zones": ["rightIndex", "right", "top"]},
    {"idx": 29, "id": "KeyU",         "x": 14.25, "y": 2.00, "zones": ["rightIndex", "right", "top"]},
    {"idx": 30, "id": "KeyI",         "x": 15.25, "y": 2.00, "zones": ["middle", "right", "top"]},
    {"idx": 31, "id": "KeyO",         "x": 16.25, "y": 2.00, "zones": ["ring", "right", "top"]},
    {"idx": 32, "id": "KeyP",         "x": 17.25, "y": 2.50, "zones": ["pinky", "right", "top"]},
    {"idx": 33, "id": "Minus",        "x": 18.25, "y": 2.50, "zones": ["pinky", "right", "top"]},

    # Row 4 (Home row): 34..45
    {"idx": 34, "id": "Equal",        "x": 0.00,  "y": 3.50, "zones": ["pinky", "left", "home"]},
    {"idx": 35, "id": "KeyA",         "x": 1.00,  "y": 3.50, "zones": ["pinky", "left", "home"]},
    {"idx": 36, "id": "KeyS",         "x": 2.00,  "y": 3.00, "zones": ["ring", "left", "home"]},
    {"idx": 37, "id": "KeyD",         "x": 3.00,  "y": 3.00, "zones": ["middle", "left", "home"]},
    {"idx": 38, "id": "KeyF",         "x": 4.00,  "y": 3.00, "zones": ["leftIndex", "left", "home"], "homing": True},
    {"idx": 39, "id": "KeyG",         "x": 5.00,  "y": 3.00, "zones": ["leftIndex", "left", "home"]},
    {"idx": 40, "id": "KeyH",         "x": 13.25, "y": 3.00, "zones": ["rightIndex", "right", "home"]},
    {"idx": 41, "id": "KeyJ",         "x": 14.25, "y": 3.00, "zones": ["rightIndex", "right", "home"], "homing": True},
    {"idx": 42, "id": "KeyK",         "x": 15.25, "y": 3.00, "zones": ["middle", "right", "home"]},
    {"idx": 43, "id": "KeyL",         "x": 16.25, "y": 3.00, "zones": ["ring", "right", "home"]},
    {"idx": 44, "id": "Semicolon",    "x": 17.25, "y": 3.50, "zones": ["pinky", "right", "home"]},
    {"idx": 45, "id": "Quote",        "x": 18.25, "y": 3.50, "zones": ["pinky", "right", "home"]},

    # Row 5 (Bottom row + upper thumbs): 46..63
    {"idx": 46, "id": "ShiftLeft",    "x": 0.00,  "y": 4.50, "zones": ["pinky", "left", "bottom"]},
    {"idx": 47, "id": "KeyZ",         "x": 1.00,  "y": 4.50, "zones": ["pinky", "left", "bottom"]},
    {"idx": 48, "id": "KeyX",         "x": 2.00,  "y": 4.00, "zones": ["ring", "left", "bottom"]},
    {"idx": 49, "id": "KeyC",         "x": 3.00,  "y": 4.00, "zones": ["middle", "left", "bottom"]},
    {"idx": 50, "id": "KeyV",         "x": 4.00,  "y": 4.00, "zones": ["leftIndex", "left", "bottom"]},
    {"idx": 51, "id": "KeyB",         "x": 5.00,  "y": 4.00, "zones": ["leftIndex", "left", "bottom"]},
    {"idx": 52, "id": "Escape",       "x": 4.85,  "y": 4.75, "rotate": 25,  "rx": 5.25,  "ry": 8.00, "zones": ["thumb", "left", "bottom"]},
    {"idx": 53, "id": "ThumbLeftT2",  "x": 5.50,  "y": 4.70, "rotate": 35,  "rx": 5.25,  "ry": 8.00, "zones": ["thumb", "left", "bottom"]},
    {"idx": 54, "id": "PageUp",       "x": 6.15,  "y": 4.55, "rotate": 45,  "rx": 5.25,  "ry": 8.00, "zones": ["thumb", "left", "bottom"]},
    {"idx": 55, "id": "ThumbRightT3", "x": 12.10, "y": 4.55, "rotate": -45, "rx": 14.00, "ry": 8.00, "zones": ["thumb", "right", "bottom"]},
    {"idx": 56, "id": "Insert",       "x": 12.75, "y": 4.70, "rotate": -35, "rx": 14.00, "ry": 8.00, "zones": ["thumb", "right", "bottom"]},
    {"idx": 57, "id": "Enter",        "x": 13.40, "y": 4.75, "rotate": -25, "rx": 14.00, "ry": 8.00, "zones": ["thumb", "right", "bottom"]},
    {"idx": 58, "id": "KeyN",         "x": 13.25, "y": 4.00, "zones": ["rightIndex", "right", "bottom"]},
    {"idx": 59, "id": "KeyM",         "x": 14.25, "y": 4.00, "zones": ["rightIndex", "right", "bottom"]},
    {"idx": 60, "id": "Comma",        "x": 15.25, "y": 4.00, "zones": ["middle", "right", "bottom"]},
    {"idx": 61, "id": "Period",       "x": 16.25, "y": 4.00, "zones": ["ring", "right", "bottom"]},
    {"idx": 62, "id": "Slash",        "x": 17.25, "y": 4.50, "zones": ["pinky", "right", "bottom"]},
    {"idx": 63, "id": "ShiftRight",   "x": 18.25, "y": 4.50, "zones": ["pinky", "right", "bottom"]},

    # Row 6 (Satellite bottom row + lower thumbs): 64..79
    {"idx": 64, "id": "GloveL6C6",    "x": 0.00,  "y": 5.50, "zones": ["pinky", "left", "bottom"]},
    {"idx": 65, "id": "Backslash",    "x": 1.00,  "y": 5.50, "zones": ["pinky", "left", "bottom"]},
    {"idx": 66, "id": "GloveL6C4",    "x": 2.00,  "y": 5.00, "zones": ["ring", "left", "bottom"]},
    {"idx": 67, "id": "GloveL6C3",    "x": 3.00,  "y": 5.00, "zones": ["middle", "left", "bottom"]},
    {"idx": 68, "id": "GloveL6C2",    "x": 4.00,  "y": 5.00, "zones": ["leftIndex", "left", "bottom"]},
    {"idx": 69, "id": "Backspace",    "x": 4.25,  "y": 5.85, "rotate": 25,  "rx": 5.25,  "ry": 8.00, "zones": ["thumb", "left", "bottom"]},
    {"idx": 70, "id": "Delete",       "x": 5.10,  "y": 5.85, "rotate": 35,  "rx": 5.25,  "ry": 8.00, "zones": ["thumb", "left", "bottom"]},
    {"idx": 71, "id": "PageDown",     "x": 5.95,  "y": 5.70, "rotate": 45,  "rx": 5.25,  "ry": 8.00, "zones": ["thumb", "left", "bottom"]},
    {"idx": 72, "id": "ThumbRightT6", "x": 12.30, "y": 5.70, "rotate": -45, "rx": 14.00, "ry": 8.00, "zones": ["thumb", "right", "bottom"]},
    {"idx": 73, "id": "Tab",          "x": 13.15, "y": 5.85, "rotate": -35, "rx": 14.00, "ry": 8.00, "zones": ["thumb", "right", "bottom"]},
    {"idx": 74, "id": "Space",        "x": 14.00, "y": 5.85, "rotate": -25, "rx": 14.00, "ry": 8.00, "zones": ["thumb", "right", "bottom"]},
    {"idx": 75, "id": "GloveR6C2",    "x": 14.25, "y": 5.00, "zones": ["rightIndex", "right", "bottom"]},
    {"idx": 76, "id": "BracketLeft",  "x": 15.25, "y": 5.00, "zones": ["middle", "right", "bottom"]},
    {"idx": 77, "id": "BracketRight", "x": 16.25, "y": 5.00, "zones": ["ring", "right", "bottom"]},
    {"idx": 78, "id": "Backquote",    "x": 17.25, "y": 5.50, "zones": ["pinky", "right", "bottom"]},
    {"idx": 79, "id": "GloveR6C6",    "x": 18.25, "y": 5.50, "zones": ["pinky", "right", "bottom"]},
]

IDX_TO_ID = {k["idx"]: k["id"] for k in GLOVE80_KEYS}

# ZMK keycode -> (unshifted char, shifted char) for US QWERTY
ZMK_CHARS: dict[str, tuple[str, str]] = {
    **{c: (c.lower(), c) for c in "ABCDEFGHIJKLMNOPQRSTUVWXYZ"},
    "N1": ("1", "!"), "N2": ("2", "@"), "N3": ("3", "#"), "N4": ("4", "$"), "N5": ("5", "%"),
    "N6": ("6", "^"), "N7": ("7", "&"), "N8": ("8", "*"), "N9": ("9", "("), "N0": ("0", ")"),
    "MINUS": ("-", "_"), "EQUAL": ("=", "+"),
    "LBKT": ("[", "{"), "RBKT": ("]", "}"),
    "BSLH": ("\\", "|"), "SEMI": (";", ":"),
    "SQT": ("'", '"'), "SINGLE_QUOTE": ("'", '"'),
    "GRAVE": ("`", "~"),
    "COMMA": (",", "<"), "DOT": (".", ">"), "FSLH": ("/", "?"),
    "SPACE": (" ", " "),
}

# Non-character key labels
ZMK_LABELS: dict[str, str] = {
    "ESC": "Esc", "BSPC": "Bksp", "BACKSPACE": "Bksp",
    "DEL": "Del", "DELETE": "Del",
    "RET": "Enter", "ENTER": "Enter",
    "TAB": "Tab", "SPACE": "Space",
    "INS": "Ins", "INSERT": "Ins",
    "PG_UP": "PgUp", "PG_DN": "PgDn", "HOME": "Home", "END": "End",
    "LEFT": "←", "DOWN": "↓", "UP": "↑", "RIGHT": "→",
    "CAPS": "Caps", "PSCRN": "PrtSc", "SLCK": "ScrLk", "KP_NUM": "NumLk",
    "PAUSE_BREAK": "Pause", "K_APP": "Menu",
    "LSHFT": "Shift", "LSFT": "Shift", "RSHFT": "RShift", "RSFT": "RShift",
    "C_MUTE": "Mute", "C_PP": "Play", "C_PREV": "Prev", "C_NEXT": "Next",
    "C_VOL_UP": "Vol+", "C_VOL_DN": "Vol-",
    "C_BRI_UP": "Bri+", "C_BRI_DN": "Bri-",
    "LCLK": "LClk", "RCLK": "RClk", "MCLK": "MClk", "MB4": "Back", "MB5": "Fwd",
    "MOVE_UP": "↑", "MOVE_DOWN": "↓", "MOVE_LEFT": "←", "MOVE_RIGHT": "→",
    "RGB_TOG": "RGB", "RGB_EFF": "Eff+", "RGB_EFR": "Eff-",
    "RGB_BRI": "Bri+", "RGB_BRD": "Bri-", "RGB_HUI": "Hue+", "RGB_HUD": "Hue-",
    "RGB_SAI": "Sat+", "RGB_SAD": "Sat-", "RGB_SPI": "Spd+", "RGB_SPD": "Spd-",
    **{f"F{i}": f"F{i}" for i in range(1, 25)},
}

# Russian ЙЦУКЕН mapping on standard QWERTY scan codes
RU_JCUKEN_CHARS: dict[str, tuple[str, str]] = {
    "Backquote": ("ё", "Ё"),
    "Digit1": ("1", "!"), "Digit2": ("2", '"'), "Digit3": ("3", "№"),
    "Digit4": ("4", ";"), "Digit5": ("5", "%"), "Digit6": ("6", ":"),
    "Digit7": ("7", "?"), "Digit8": ("8", "*"), "Digit9": ("9", "("), "Digit0": ("0", ")"),
    "Minus": ("-", "_"),
    "KeyQ": ("й", "Й"), "KeyW": ("ц", "Ц"), "KeyE": ("у", "У"), "KeyR": ("к", "К"), "KeyT": ("е", "Е"),
    "KeyY": ("н", "Н"), "KeyU": ("г", "Г"), "KeyI": ("ш", "Ш"), "KeyO": ("щ", "Щ"), "KeyP": ("з", "З"),
    "BracketLeft": ("х", "Х"), "BracketRight": ("ъ", "Ъ"),
    "Backslash": ("\\", "/"),
    "KeyA": ("ф", "Ф"), "KeyS": ("ы", "Ы"), "KeyD": ("в", "В"), "KeyF": ("а", "А"), "KeyG": ("п", "П"),
    "KeyH": ("р", "Р"), "KeyJ": ("о", "О"), "KeyK": ("л", "Л"), "KeyL": ("д", "Д"),
    "Semicolon": ("ж", "Ж"), "Quote": ("э", "Э"),
    "KeyZ": ("я", "Я"), "KeyX": ("ч", "Ч"), "KeyC": ("с", "С"), "KeyV": ("м", "М"), "KeyB": ("и", "И"),
    "KeyN": ("т", "Т"), "KeyM": ("ь", "Ь"), "Comma": ("б", "Б"), "Period": ("ю", "Ю"),
    "Slash": (".", ","),
    "Space": (" ", " "),
}


def symbol_accent(ch: str) -> str:
    if ch in "()[]{}<>":
        return "bracket"
    if ch in "'\"`":
        return "quote"
    if ch in "+-*/=|^&%$#@!~?:;":
        return "operator"
    if ch in "0123456789":
        return "number"
    return "punctuation"


def parse_zmk_key(k: dict[str, Any]) -> dict[str, Any] | None:
    """Parse a single ZMK key object from sunaku keymap.json into label/hold/accent/chars."""
    val = k.get("value", "")
    params = k.get("params", [])
    dec = k.get("decoration") or {}

    if val in ("&none", "&trans", ""):
        return None

    if val == "&kp" and params:
        p0 = params[0]
        code = p0.get("value", "")
        if code == "LS" and p0.get("params"):
            inner = p0["params"][0].get("value", "")
            if inner in ZMK_CHARS:
                ch = ZMK_CHARS[inner][1]
                return {"label": ch, "chars": [ord(ch)], "accent": symbol_accent(ch)}
            if inner == "TAB":
                return {"label": "S-Tab", "accent": "nav"}
            return {"label": f"S-{ZMK_LABELS.get(inner, inner)}"}
        if code in ZMK_CHARS:
            lo, hi = ZMK_CHARS[code]
            if code == "SPACE":
                return {"label": "Space", "chars": [0x20]}
            return {
                "label": lo.upper() if lo.isalpha() else lo,
                "chars": [ord(lo)] if not lo.isalpha() else [ord(lo), ord(hi)],
                "accent": symbol_accent(lo) if not lo.isalpha() else None,
            }
        lbl = ZMK_LABELS.get(code, code)
        accent = "nav" if code in ("LEFT", "DOWN", "UP", "RIGHT", "HOME", "END", "PG_UP", "PG_DN") else None
        return {"label": lbl, "accent": accent}

    if val == "&sk" and params:
        code = params[0].get("value", "")
        return {"label": ZMK_LABELS.get(code, code), "accent": "shift"}

    if val == "&mkp" and params:
        code = params[0].get("value", "")
        return {"label": ZMK_LABELS.get(code, code), "accent": "nav"}

    if val == "&mmv" and params:
        code = params[0].get("value", "")
        return {"label": ZMK_LABELS.get(code, code), "accent": "nav"}

    if val == "&rgb_ug" and params:
        code = params[0].get("value", "")
        return {"label": ZMK_LABELS.get(code, code), "accent": "operator"}

    if val == "&magic":
        return {"label": "Magic", "accent": "muted"}

    if val == "Custom" and params:
        expr = params[0].get("value", "")
        if "LEFT_PINKY_MOD" in expr or "RIGHT_PINKY_MOD" in expr:
            return {"label": "Gui", "accent": "gui"}
        if "LEFT_RINGY_MOD" in expr or "RIGHT_RINGY_MOD" in expr:
            return {"label": "Alt", "accent": "alt"}
        if "LEFT_MIDDY_MOD" in expr or "RIGHT_MIDDY_MOD" in expr:
            return {"label": "Ctrl", "accent": "ctrl"}
        if "LEFT_INDEX_MOD" in expr or "RIGHT_INDEX_MOD" in expr:
            return {"label": "Shift", "accent": "shift"}
        if expr.startswith("&tog LAYER_"):
            lname = expr.split("LAYER_")[1]
            return {"label": f"Lock", "hold": lname, "accent": "layer"}
        if expr.startswith("&mo LAYER_Mouse_"):
            spd = expr.split("LAYER_Mouse_")[1].capitalize()
            return {"label": spd, "accent": "quote"}
        if "&msc MOUSE_SCROLL_" in expr:
            d = expr.split("MOUSE_SCROLL_")[1]
            arrows = {"UP": "Scr↑", "DOWN": "Scr↓", "LEFT": "Scr←", "RIGHT": "Scr→"}
            return {"label": arrows.get(d, "Scr"), "accent": "operator"}
        if "&triple_backtick" in expr:
            return {"label": "```", "accent": "quote"}
        if "&dot_dot" in expr:
            return {"label": "..", "accent": "punctuation"}
        if "&select_all" in expr:
            return {"label": "All", "accent": "operator"}
        if "&select_line" in expr:
            return {"label": "Line", "accent": "operator"}
        if "&select_word" in expr:
            return {"label": "Word", "accent": "operator"}
        if "_UNDO" in expr:
            return {"label": "Undo", "accent": "layer"}
        if "_REDO" in expr:
            return {"label": "Redo", "accent": "layer"}
        if "_CUT" in expr:
            return {"label": "Cut", "accent": "shift"}
        if "_COPY" in expr:
            return {"label": "Copy", "accent": "shift"}
        if "_PASTE" in expr:
            return {"label": "Paste", "accent": "shift"}
        if "_FIND_PREV" in expr:
            return {"label": "Find◀", "accent": "layer"}
        if "_FIND_NEXT" in expr:
            return {"label": "Find▶", "accent": "layer"}
        if "_FIND" in expr:
            return {"label": "Find", "accent": "layer"}
        if "_LOCK" in expr:
            return {"label": "Lock", "accent": "layer"}
        if "_SLEEP" in expr:
            return {"label": "Sleep", "accent": "layer"}
        if "_POWER" in expr:
            return {"label": "Power", "accent": "layer"}
        if "linux_magic_sysrq" in expr:
            return {"label": "SysRq", "accent": "muted"}
        if "dec" and dec.get("label"):
            return {"label": dec["label"]}
        return None

    return None


def build_base_decorations(
    zmk_layer: list[dict[str, Any]],
    *,
    is_russian: bool = False,
) -> dict[str, dict[str, Any]]:
    """Build Sunaku-style base layer key annotations (HRM badges + purple layer activators)."""
    keys: dict[str, dict[str, Any]] = {}
    hrm_map = {
        "LeftPinky": ("Gui", "gui"),
        "RightPinky": ("Gui", "gui"),
        "LeftRingy": ("Alt", "alt"),
        "RightRingy": ("Alt", "alt"),
        "LeftMiddy": ("Ctrl", "ctrl"),
        "RightMiddy": ("Ctrl", "ctrl"),
        "LeftIndex": ("Shift", "shift"),
        "RightIndex": ("Shift", "shift"),
    }
    layer_id_map = {
        "Symbol": ("symbol", "Symbol"),
        "Number": ("number", "Number"),
        "Cursor": ("cursor", "Cursor"),
        "Function": ("function", "Fn"),
        "Mouse": ("mouse", "Mouse"),
        "System": ("system", "System"),
    }

    for idx, k in enumerate(zmk_layer):
        key_id = IDX_TO_ID[idx]
        val = k.get("value", "")
        params = k.get("params", [])

        if is_russian and key_id == "Equal":
            keys[key_id] = {"label": "Caps", "hold": "EN↔RU", "accent": "layer"}
            continue

        if val == "&magic":
            keys[key_id] = {"label": "Magic", "accent": "muted"}
            continue

        if val == "&kp" and params:
            code = params[0].get("value", "")
            if code in ("PG_UP", "PG_DN"):
                keys[key_id] = {"label": ZMK_LABELS[code]}
            continue

        if val == "Custom" and params:
            expr = params[0].get("value", "")
            matched_hrm = False
            for hrm_name, (hrm_lbl, hrm_acc) in hrm_map.items():
                if f"&{hrm_name}" in expr:
                    keys[key_id] = {"hold": hrm_lbl, "accent": hrm_acc}
                    matched_hrm = True
                    break
            if matched_hrm:
                continue

            if "&sticky_key_modtap" in expr:
                lbl = "RShift" if "RSFT" in expr else "Shift"
                keys[key_id] = {"label": lbl, "accent": "shift"}
                continue

            if "&parang_left" in expr:
                keys[key_id] = {"label": "(", "shiftLabel": "<"}
                continue

            if "&parang_right" in expr:
                keys[key_id] = {"label": ")", "shiftLabel": ">"}
                continue

            if "&thums_up" in expr:
                keys[key_id] = {"label": "Scr↑", "accent": "muted"}
                continue

            if "&thums_down" in expr:
                keys[key_id] = {"label": "Scr↓", "accent": "muted"}
                continue

            if "&mo LAYER_Lower" in expr:
                keys[key_id] = {"label": "Lower", "accent": "lower"}
                continue

            if "&thumb LAYER_" in expr or "&space LAYER_" in expr or "&stumb LAYER_" in expr:
                parts = expr.split()
                layer_token = parts[1].replace("LAYER_", "") if len(parts) > 1 else ""
                tap_code = parts[2] if len(parts) > 2 else ""
                tap_lbl = ZMK_LABELS.get(tap_code, tap_code)
                if layer_token == "Lower":
                    keys[key_id] = {"label": tap_lbl, "hold": "Lower", "accent": "lower"}
                elif layer_token in ("Emoji", "World"):
                    keys[key_id] = {"label": "Shift", "hold": layer_token, "accent": "layer"}
                elif layer_token in layer_id_map:
                    lid, short_name = layer_id_map[layer_token]
                    entry: dict[str, Any] = {
                        "hold": short_name,
                        "accent": "layer",
                        "activatesLayer": lid,
                    }
                    # For single alpha letter (like Enthium's R on thumb), CharacterDict renders the letter.
                    if not (len(tap_code) == 1 and tap_code.isalpha()):
                        entry["label"] = tap_lbl
                    keys[key_id] = entry
                continue

    return keys


def build_base_character_dict(zmk_layer: list[dict[str, Any]]) -> dict[str, list[int]]:
    """Build keybr CharacterDict for a base ZMK layer (QWERTY or Enthium)."""
    chars: dict[str, list[int]] = {}
    for idx, k in enumerate(zmk_layer):
        key_id = IDX_TO_ID[idx]
        val = k.get("value", "")
        params = k.get("params", [])

        if val == "&kp" and params:
            code = params[0].get("value", "")
            if code in ZMK_CHARS:
                lo, hi = ZMK_CHARS[code]
                chars[key_id] = [ord(lo)] if lo == hi else [ord(lo), ord(hi)]
        elif val == "Custom" and params:
            expr = params[0].get("value", "")
            # HRM: &LeftPinky (A, LAYER_QWERTY)
            if "(" in expr and "," in expr:
                code = expr.split("(")[1].split(",")[0].strip()
                if code in ZMK_CHARS:
                    lo, hi = ZMK_CHARS[code]
                    chars[key_id] = [ord(lo), ord(hi)]
            elif "&parang_left" in expr:
                chars[key_id] = [ord("("), ord("<")]
            elif "&parang_right" in expr:
                chars[key_id] = [ord(")"), ord(">")]
            elif "&space LAYER_" in expr or "&thumb LAYER_" in expr:
                parts = expr.split()
                tap_code = parts[2] if len(parts) > 2 else ""
                if tap_code == "SPACE":
                    chars[key_id] = [0x20]
                elif tap_code in ZMK_CHARS:
                    lo, hi = ZMK_CHARS[tap_code]
                    chars[key_id] = [ord(lo), ord(hi)]
    return chars


def build_overlay_layer(
    data: dict[str, Any],
    zmk_name: str,
    layer_id: str,
    display_name: str,
    trigger_keys: list[str],
    *,
    hintable: bool = False,
    prefer_symbols: bool = False,
) -> dict[str, Any]:
    zmk_layer = data["layers"][data["layer_names"].index(zmk_name)]
    keys: dict[str, dict[str, Any]] = {}
    for idx, k in enumerate(zmk_layer):
        key_id = IDX_TO_ID[idx]
        parsed = parse_zmk_key(k)
        if parsed is None:
            continue
        # Clean None values
        entry = {ek: ev for ek, ev in parsed.items() if ev is not None}
        # Mark trigger key clearly as "HOLD"
        if key_id in trigger_keys:
            entry = {"label": display_name, "hold": "HOLD", "accent": "layer"}
        keys[key_id] = entry
    return {
        "id": layer_id,
        "name": display_name,
        "triggerKeys": trigger_keys,
        "hintable": hintable,
        "preferSymbols": prefer_symbols,
        "keys": keys,
    }


def ts_format_geometry() -> str:
    lines = [
        "// Generated by scripts/generate-glove80-v52.py from sunaku/glove80-keymaps v52.",
        "",
        'import { type GeometryDict } from "../types.ts";',
        "",
        "export const GLOVE80: GeometryDict = {",
    ]
    for k in GLOVE80_KEYS:
        props = [f"x: {k['x']}", f"y: {k['y']}"]
        if "rotate" in k:
            props.append(f"rotate: {k['rotate']}")
            props.append(f"rx: {k['rx']}")
            props.append(f"ry: {k['ry']}")
        zones_str = ", ".join(f'"{z}"' for z in k["zones"])
        props.append(f"zones: [{zones_str}]")
        if k.get("homing"):
            props.append("homing: true")
        lines.append(f"  {k['id']}: {{ {', '.join(props)} }},")
    lines.append("};")
    lines.append("")
    return "\n".join(lines)


def ts_format_chardict(export_name: str, chars: dict[str, list[int]]) -> str:
    lines = [
        "// Generated by scripts/generate-glove80-v52.py from sunaku/glove80-keymaps v52.",
        "",
        'import { type CharacterDict } from "../types.ts";',
        "",
        "// prettier-ignore",
        f"export const {export_name}: CharacterDict = {{",
    ]
    for key_id, cps in chars.items():
        vals = ", ".join(f"0x{cp:04x}" for cp in cps)
        lines.append(f"  {key_id}: [{vals}],")
    lines.append("};")
    lines.append("")
    return "\n".join(lines)


def main() -> None:
    repo_root = Path(__file__).resolve().parent.parent
    local_keymap = Path(sys.argv[1]) if len(sys.argv) > 1 else None
    if local_keymap and local_keymap.exists():
        data = json.loads(local_keymap.read_text(encoding="utf-8"))
    else:
        data = json.loads(urllib.request.urlopen(KEYMAP_URL).read().decode("utf-8"))

    qwerty_zmk = data["layers"][data["layer_names"].index("QWERTY")]
    enthium_zmk = data["layers"][data["layer_names"].index("Enthium")]

    # 1. Geometry
    geom_path = repo_root / "packages/keybr-keyboard/lib/geometry/glove80.ts"
    geom_path.write_text(ts_format_geometry(), encoding="utf-8")

    # 2. Base CharacterDicts
    qwerty_chars = build_base_character_dict(qwerty_zmk)
    enthium_chars = build_base_character_dict(enthium_zmk)
    ru_chars: dict[str, list[int]] = {}
    for key_id, (lo, hi) in RU_JCUKEN_CHARS.items():
        ru_chars[key_id] = [ord(lo)] if lo == hi else [ord(lo), ord(hi)]

    (repo_root / "packages/keybr-keyboard/lib/layout/en_glove80_qwerty.ts").write_text(
        ts_format_chardict("LAYOUT_EN_GLOVE80_QWERTY", qwerty_chars),
        encoding="utf-8",
    )
    (repo_root / "packages/keybr-keyboard/lib/layout/en_glove80_enthium.ts").write_text(
        ts_format_chardict("LAYOUT_EN_GLOVE80_ENTHIUM", enthium_chars),
        encoding="utf-8",
    )
    (repo_root / "packages/keybr-keyboard/lib/layout/ru_glove80_jcuken.ts").write_text(
        ts_format_chardict("LAYOUT_RU_GLOVE80_JCUKEN", ru_chars),
        encoding="utf-8",
    )

    # 3. Layers for QWERTY, Russian ЙЦУКЕН, and Enthium v14
    def build_layer_set(base_zmk: list[dict[str, Any]], base_name: str, *, is_russian: bool = False):
        return [
            {
                "id": "base",
                "name": base_name,
                "triggerKeys": [],
                "hintable": False,
                "keys": build_base_decorations(base_zmk, is_russian=is_russian),
            },
            build_overlay_layer(data, "Symbol",   "symbol",   "Symbol",   ["Space"],     hintable=True, prefer_symbols=True),
            build_overlay_layer(data, "Number",   "number",   "Number",   ["Delete"],    hintable=True, prefer_symbols=False),
            build_overlay_layer(data, "Cursor",   "cursor",   "Cursor",   ["Backspace"], hintable=False),
            build_overlay_layer(data, "Function", "function", "Function", ["Escape"],    hintable=False),
            build_overlay_layer(data, "Mouse",    "mouse",    "Mouse",    ["Tab"],       hintable=False),
            build_overlay_layer(data, "System",   "system",   "System",   ["Enter"],     hintable=False),
        ]

    qwerty_layers = build_layer_set(qwerty_zmk, "Base (QWERTY)")
    ru_layers = build_layer_set(qwerty_zmk, "Base (ЙЦУКЕН)", is_russian=True)
    enthium_layers = build_layer_set(enthium_zmk, "Base (Enthium v14)")

    layers_ts = "\n".join([
        "// Generated by scripts/generate-glove80-v52.py from sunaku/glove80-keymaps v52.",
        "",
        'import { type KeyboardLayerDef } from "../types.ts";',
        "",
        f"export const LAYERS_EN_GLOVE80_QWERTY: readonly KeyboardLayerDef[] = {json.dumps(qwerty_layers, indent=2, ensure_ascii=False)};",
        "",
        f"export const LAYERS_RU_GLOVE80_JCUKEN: readonly KeyboardLayerDef[] = {json.dumps(ru_layers, indent=2, ensure_ascii=False)};",
        "",
        f"export const LAYERS_EN_GLOVE80_ENTHIUM: readonly KeyboardLayerDef[] = {json.dumps(enthium_layers, indent=2, ensure_ascii=False)};",
        "",
    ])
    (repo_root / "packages/keybr-keyboard/lib/layout/glove80_v52_layers.ts").write_text(
        layers_ts,
        encoding="utf-8",
    )
    print("Generated Glove80 v52 geometry, layouts, and layer definitions successfully.")


if __name__ == "__main__":
    main()
