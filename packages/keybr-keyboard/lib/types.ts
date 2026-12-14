import { type CodePoint } from "@keybr/unicode";

export type WeightedCodePointSet = {
  readonly size: number;
  has(codePoint: CodePoint): boolean;
  weight(codePoint: CodePoint): number;
} & Iterable<CodePoint>;

export type KeyId = string;

export type LayerId = string;

export type LayerAccent =
  | "layer"
  | "lower"
  | "shift"
  | "ctrl"
  | "alt"
  | "gui"
  | "bracket"
  | "operator"
  | "punctuation"
  | "quote"
  | "number"
  | "nav"
  | "muted";

export type KeyboardLayerKey = {
  /** Primary display legend on this layer (overrides base character legend when shown). */
  readonly label?: string;
  /** Secondary top/shift display legend on this layer. */
  readonly shiftLabel?: string;
  /** Bottom hold legend (e.g. "Alt", "Ctrl", "Shift", "Gui", "Symbol", "Number"). */
  readonly hold?: string;
  /** Semantic color accent inspired by Sunaku's Glove80 diagrams. */
  readonly accent?: LayerAccent;
  /** If holding/hovering this key previews another layer. */
  readonly activatesLayer?: LayerId;
  /** Character(s) produced by tapping this key on this layer (for hints/combos). */
  readonly chars?: readonly (Character | null)[];
};

export type KeyboardLayerDef = {
  readonly id: LayerId;
  readonly name: string;
  /** Physical key ID(s) held to activate this layer. */
  readonly triggerKeys: readonly KeyId[];
  /** Whether PointersLayer / reverse emulation should map characters from this layer. */
  readonly hintable?: boolean;
  /** Prefer this layer over Base for symbols (excluding base letters, digits, space, comma, period). */
  readonly preferSymbols?: boolean;
  readonly keys: { readonly [id: KeyId]: KeyboardLayerKey };
};

export type ZoneId =
  // Finger zones.
  | "pinky"
  | "ring"
  | "middle"
  | "leftIndex"
  | "rightIndex"
  | "thumb"
  // Hand zones.
  | "left"
  | "right"
  // Row zones.
  | "digit"
  | "top"
  | "home"
  | "bottom";

export type DeadCharacter = { readonly dead: CodePoint };

export type SpecialCharacter = { readonly special: CodePoint };

export type LigatureCharacter = { readonly ligature: string };

export type Character =
  CodePoint | DeadCharacter | SpecialCharacter | LigatureCharacter;

export type CharacterDict = {
  readonly [id: KeyId]: readonly (Character | null)[];
};

export type GeometryDict = {
  readonly [id: KeyId]: {
    readonly x: number;
    readonly y: number;
    readonly w?: number;
    readonly h?: number;
    readonly rotate?: number;
    readonly rx?: number;
    readonly ry?: number;
    readonly labels?: readonly LabelShape[];
    readonly shape?: string;
    readonly zones?: readonly ZoneId[];
    readonly homing?: boolean;
  };
};

/** A static text label on a key cap. */
export type LabelShape = {
  readonly text: string;
  readonly pos?: readonly [x: number, y: number];
  readonly align?: readonly [
    h: /* start */ "s" | /* middle */ "m" | /* end */ "e",
    v: /* bottom */ "b" | /* middle */ "m" | /* top */ "t",
  ];
};

export type ZoneFilter = {
  readonly zones: readonly ZoneId[];
  readonly dead: boolean;
  readonly shift: boolean;
  readonly alt: boolean;
};
