import assert from "node:assert/strict";
import test from "node:test";
import { Geometry } from "./geometry.ts";
import { Layout } from "./layout.ts";
import { loadKeyboard } from "./load.ts";

test("Glove80 v52 QWERTY loads 80 keys and routes symbols to Symbol layer", () => {
  const kb = loadKeyboard(Layout.EN_GLOVE80_QWERTY, Geometry.GLOVE80);

  assert.equal(kb.shapes.size, 80);
  assert.equal(kb.layers.length, 7);

  // Base letters stay on base layer.
  const aCombo = kb.getCombo("a".codePointAt(0)!);
  assert.ok(aCombo);
  assert.equal(aCombo.id, "KeyA");
  assert.equal(aCombo.layerId, null);

  // Comma and period stay on base layer.
  assert.equal(kb.getCombo(",".codePointAt(0)!)?.layerId, null);
  assert.equal(kb.getCombo(".".codePointAt(0)!)?.layerId, null);

  // Programming symbols route to Symbol layer triggered by Space thumb key.
  for (const sym of [
    "{",
    "}",
    "[",
    "]",
    "(",
    ")",
    "=",
    "+",
    "-",
    "_",
    ";",
    ":",
  ]) {
    const combo = kb.getCombo(sym.codePointAt(0)!);
    assert.ok(combo, `missing combo for ${sym}`);
    assert.equal(combo.layerId, "symbol", `expected symbol layer for ${sym}`);
    assert.deepEqual(combo.layerTriggerKeys, ["Space"]);
  }

  // Trigger lookup works for interactive hover/click layer preview.
  assert.equal(kb.getLayerForTrigger("Space")?.id, "symbol");
  assert.equal(kb.getLayerForTrigger("Delete")?.id, "number");
  assert.equal(kb.getLayerForTrigger("Backspace")?.id, "cursor");
  assert.equal(kb.getLayerForTrigger("Escape")?.id, "function");
  assert.equal(kb.getLayerForTrigger("Tab")?.id, "mouse");
  assert.equal(kb.getLayerForTrigger("Enter")?.id, "system");
});

test("Glove80 v52 Enthium v14 puts R on right thumb and Space on left thumb", () => {
  const kb = loadKeyboard(Layout.EN_GLOVE80_ENTHIUM, Geometry.GLOVE80);

  assert.equal(kb.shapes.size, 80);
  assert.equal(kb.getCombo("r".codePointAt(0)!)?.id, "Space");
  assert.equal(kb.getCombo(" ".codePointAt(0)!)?.id, "Backspace");
  assert.equal(kb.getCombo("{".codePointAt(0)!)?.layerId, "symbol");
});

test("Glove80 v52 Russian JCUKEN maps all 33 Cyrillic letters on base layer", () => {
  const kb = loadKeyboard(Layout.RU_GLOVE80_JCUKEN, Geometry.GLOVE80);

  assert.equal(kb.shapes.size, 80);
  const alphabet = "абвгдеёжзийклмнопрстуфхцчшщъыьэюя";
  for (const ch of alphabet) {
    const combo = kb.getCombo(ch.codePointAt(0)!);
    assert.ok(combo, `missing Cyrillic combo for ${ch}`);
    assert.equal(
      combo.layerId,
      null,
      `Cyrillic ${ch} should stay on base layer`,
    );
  }
  assert.equal(kb.getCombo("х".codePointAt(0)!)?.id, "BracketLeft");
  assert.equal(kb.getCombo("ъ".codePointAt(0)!)?.id, "BracketRight");
  assert.equal(kb.getCombo("ё".codePointAt(0)!)?.id, "Backquote");
  assert.equal(kb.getCombo("{".codePointAt(0)!)?.layerId, "symbol");
});
