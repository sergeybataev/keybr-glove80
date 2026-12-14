#!/usr/bin/env python3
"""
Build an importable MoErgo Glove80 Layout Editor JSON from Sunaku's
Glorious Engrammer v52 keymap.json, customized for:
  - macOS (#define OPERATING_SYSTEM 'M')
  - Beginner-friendly Home Row Mods (#define DIFFICULTY_LEVEL 2)
  - QWERTY promoted to base layer #0 (Enthium moved to #3)
  - Caps Lock (&kp CAPS) on key 34 (left-outer home row) for fast macOS EN<->RU switching
  - '=' preserved on key 22 (left-outer top row)
"""

from __future__ import annotations

import json
import sys
import time
import urllib.request
import uuid
from pathlib import Path

KEYMAP_URL = "https://raw.githubusercontent.com/sunaku/glove80-keymaps/v52/keymap.json"


def main() -> None:
    repo_root = Path(__file__).resolve().parent.parent
    local_keymap = Path(sys.argv[1]) if len(sys.argv) > 1 else None
    if local_keymap and local_keymap.exists():
        data = json.loads(local_keymap.read_text(encoding="utf-8"))
    else:
        data = json.loads(urllib.request.urlopen(KEYMAP_URL).read().decode("utf-8"))

    # 1. Swap QWERTY (idx 3) into base layer #0 and Enthium (idx 0) into idx 3
    #    so macOS mode + bilateral HRM enforcement work natively on QWERTY,
    #    while all other layer indices (4..31) remain unchanged.
    names: list[str] = data["layer_names"]
    layers: list[list[dict]] = data["layers"]
    idx_enthium = names.index("Enthium")
    idx_qwerty = names.index("QWERTY")
    names[idx_enthium], names[idx_qwerty] = names[idx_qwerty], names[idx_enthium]
    layers[idx_enthium], layers[idx_qwerty] = layers[idx_qwerty], layers[idx_enthium]
    assert names[0] == "QWERTY", f"Expected QWERTY at layer 0, got {names[0]}"

    # 2. Bind key 34 (classic CapsLock spot, left of A) to &kp CAPS for macOS EN<->RU,
    #    and keep '=' on key 22 (left of Q) so base layer still has '=' if needed.
    qwerty_layer = layers[0]
    qwerty_layer[34] = {
        "value": "&kp",
        "params": [{"value": "CAPS"}],
        "decoration": {
            "label": "Caps",
            "background": "#d1c4e9ff",
            "description": "Caps Lock (macOS EN <-> RU input source switch).",
        },
    }
    qwerty_layer[22] = {
        "value": "&kp",
        "params": [{"value": "EQUAL"}],
    }

    # 3. Set macOS + beginner-friendly HRM (DIFFICULTY_LEVEL 2 = 400ms)
    behaviors: str = data["custom_defined_behaviors"]
    behaviors = behaviors.replace(
        "#define OPERATING_SYSTEM 'L' // choose 'L'inux, 'M'acOS, or 'W'indows",
        "#define OPERATING_SYSTEM 'M' // choose 'L'inux, 'M'acOS, or 'W'indows",
        1,
    )
    behaviors = behaviors.replace(
        "#define DIFFICULTY_LEVEL  0  // 0:custom, 1:easy -> 5:hard (see below)",
        "#define DIFFICULTY_LEVEL  2  // 0:custom, 1:easy -> 5:hard (see below)",
        1,
    )
    assert "#define OPERATING_SYSTEM 'M'" in behaviors
    assert "#define DIFFICULTY_LEVEL  2" in behaviors
    data["custom_defined_behaviors"] = behaviors

    # 4. Metadata for clean import into MoErgo My Layouts
    data["parent_uuid"] = data.get("uuid", "909a8599-903f-44f3-a51e-5130ecdf2999")
    data["uuid"] = str(uuid.uuid4())
    data["date"] = int(time.time())
    data["unlisted"] = True
    data["title"] = "Glorious Engrammer v52 (macOS QWERTY + RU CapsLock)"
    data["notes"] = (
        "Based on Sunaku's Glorious Engrammer v52.\n"
        "- Base layer #0: QWERTY (Enthium v14 kept at #3 via Magic+3)\n"
        "- OPERATING_SYSTEM = 'M' (macOS home-row mods & Cmd shortcuts)\n"
        "- DIFFICULTY_LEVEL = 2 (beginner-friendly 400ms HRM)\n"
        "- Key 34 (left of A): Caps Lock for fast macOS EN<->RU switching (all 33 Cyrillic letters work on base layer; '=' moved to key 22 above it)"
    )

    out_dir = repo_root / "glove80-layouts"
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "glorious-engrammer-v52-macos-qwerty-ru.json"
    out_path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Wrote {out_path} ({out_path.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
