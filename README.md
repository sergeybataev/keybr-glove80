# keybr-glove80 — [keybr.com](https://www.keybr.com/) with MoErgo Glove80 & Glorious Engrammer v52 Layer Hints

Fork of [aradzie/keybr.com](https://github.com/aradzie/keybr.com) adding native **MoErgo Glove80** 80-key split contoured geometry and **Sunaku's Glorious Engrammer v52** multi-layer hints:

* **Full 80-key Glove80 geometry** with columnar stagger and angled 6-key thumb clusters (`Geometry.GLOVE80`).
* **Glorious Engrammer v52 layouts** generated from `sunaku/glove80-keymaps` `v52`:
  * `Glove80 v52 (QWERTY)` (English)
  * `Glove80 v52 (Enthium v14)` (English, with `R` on right thumb and `Space` on left thumb)
  * `Glove80 v52 (ЙЦУКЕН)` (Russian, with `Х Ъ Ё` on right bottom satellite row and `Caps` on left outer home key)
* **Auto-switching Symbol layer hints:** When the next character in a lesson lives on the Symbol layer (`{ } [ ] ( ) = + - _ ; : ' " / \ | ~` etc.), the virtual Glove80 flips to the Symbol layer and highlights both the purple **Space/Symbol thumb key** and the target key.
* **Interactive layer preview:** Hover or click the purple thumb keys (or the layer pill bar below the keyboard) to inspect `Base`, `Symbol`, `Number`, `Cursor`, `Function`, `Mouse`, and `System` layers — just like [Sunaku's interactive layer map](https://sunaku.github.io/moergo-glove80-keyboard.html#layers).
* **Re-generatable:** Run `python3 scripts/generate-glove80-v52.py` to refresh layouts from `sunaku/glove80-keymaps`.

---

[![CI](https://github.com/aradzie/keybr.com/actions/workflows/ci.yml/badge.svg)](https://github.com/aradzie/keybr.com/actions/workflows/ci.yml)

## About [keybr.com](https://www.keybr.com/)

<p align="center">
    <img src="assets/screenshot.png" alt="screenshot" width="600"/>
</p>

It's the smartest way to learn touch typing and improve your typing speed.
On the surface, it looks pretty simple: it shows you a piece of text, and you type it out.
But the devil is in the details — keybr.com offers a few unique features:

* keybr.com tracks every single keystroke and computes statistics for each individual key.
* It automatically generates lessons that focus on your weakest keys.
* You can set your own target typing speed, and it tracks your progress toward that goal.
* It starts with a small set of the most frequent letters in your language.
* More letters are added once you reach the target speed with the current ones.
* It can even predict how many more lessons you will need to complete to reach your target speed.
* It provides a beautiful profile page with detailed graphs showing your learning progress.
* It offers plenty of modes and configuration options.

<p align="center">
    <img src="docs/assets/graph.png" alt="screenshot" width="600"/>
</p>

## Can I contribute?

Yes!

* **[Give us a ⭐️.](https://github.com/aradzie/keybr.com)** Help this project gain visibility and stand out.
* **[Report a bug.](https://github.com/aradzie/keybr.com/issues)** If something is not working, let us know.
* **[Suggest a feature.](https://github.com/aradzie/keybr.com/issues)** We are open to new ideas.
* **[Translate.](./docs/translations.md)** If you want to see keybr.com in your language.
* **[Getting started.](./docs/getting_started.md)** Launch a local instance of keybr.com, make a pull request.
* **[Add a keyboard.](docs/custom_keyboard.md)** Add a custom keyboard to keybr.com
* **[Add a language.](docs/custom_language.md)** Add a custom language to keybr.com
* **[Join our Discord server](https://discord.gg/gY4RA4enVH).** To discuss things in a less formal way.

## License

Released under the GNU Affero General Public License v3.0.
