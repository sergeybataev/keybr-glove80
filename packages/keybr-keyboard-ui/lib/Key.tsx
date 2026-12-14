import {
  type DeadCharacter,
  type KeyboardLayerKey,
  KeyCharacters,
  type KeyShape,
  type LabelShape,
  type Language,
  type LayerAccent,
  type LigatureCharacter,
} from "@keybr/keyboard";
import { type CodePoint, isDiacritic } from "@keybr/unicode";
import { type ClassName, type MouseProps } from "@keybr/widget";
import { clsx } from "clsx";
import { type FunctionComponent, memo, type ReactNode } from "react";
import * as styles from "./Key.module.less";
import { keyGap, keySize } from "./shapes.tsx";

export type KeyProps = {
  readonly depressed?: boolean;
  readonly toggled?: boolean;
  readonly showColors?: boolean;
} & MouseProps;

export function makeKeyComponent(
  { letterName }: Language,
  shape: KeyShape,
  layerKey: KeyboardLayerKey | null = null,
  isOverlay: boolean = false,
): FunctionComponent<KeyProps> {
  const { isCodePoint, isDead, isLigature } = KeyCharacters;
  const { id, a, b, c, d } = shape;
  const x = shape.x * keySize;
  const y = shape.y * keySize;
  const w = shape.w * keySize - keyGap;
  const h = shape.h * keySize - keyGap;
  const children: ReactNode[] = [];
  children.push(
    shape.shape ? (
      <path className={styles.button} d={shape.shape} />
    ) : (
      <rect
        className={styles.button}
        x={0}
        y={0}
        width={w}
        height={h}
        rx={shape.rotate !== 0 ? 3 : undefined}
        ry={shape.rotate !== 0 ? 3 : undefined}
      />
    ),
  );
  if (shape.homing) {
    const bumpY = !isOverlay && layerKey?.hold != null ? h - 14 : h - 5;
    children.push(
      <circle className={styles.bump} cx={w / 2} cy={bumpY} r={2.5} />,
    );
  }
  if (isOverlay) {
    if (layerKey != null) {
      if (layerKey.label != null) {
        const labelY = layerKey.hold != null ? 14 : h / 2;
        const labelClass =
          layerKey.label.length <= 2
            ? styles.layerPrimarySymbol
            : styles.secondarySymbol;
        children.push(
          makeLabel(
            {
              text: layerKey.label,
              pos: [w / 2, labelY],
              align: ["m", "m"],
            },
            labelClass,
          ),
        );
      }
      if (layerKey.hold != null) {
        children.push(
          makeLabel(
            {
              text: layerKey.hold,
              pos: [w / 2, h - 8],
              align: ["m", "m"],
            },
            styles.holdSymbol,
          ),
        );
      }
    }
  } else {
    for (const label of shape.labels) {
      children.push(makeLabel(label));
    }
    const ta = isCodePoint(a);
    const tb = isCodePoint(b);
    const tc = isCodePoint(c);
    const td = isCodePoint(d);
    const ab = ta && tb && letterName(a) === letterName(b);
    const cd = tc && td && letterName(c) === letterName(d);
    const hasBaseSymbol =
      (ta && a !== 0x0020) ||
      tb ||
      tc ||
      td ||
      isDead(a) ||
      isDead(b) ||
      isDead(c) ||
      isDead(d) ||
      isLigature(a) ||
      isLigature(b) ||
      isLigature(c) ||
      isLigature(d);

    if (ta && !ab) {
      children.push(makeCodePointLabel(a, 10, 27, styles.secondarySymbol));
    }
    if (tb && !ab) {
      children.push(makeCodePointLabel(b, 10, 12, styles.secondarySymbol));
    }
    if (tc && !cd) {
      children.push(makeCodePointLabel(c, 25, 27, styles.secondarySymbol));
    }
    if (td && !cd) {
      children.push(makeCodePointLabel(d, 25, 12, styles.secondarySymbol));
    }
    if (ta && ab) {
      children.push(makeCodePointLabel(a, 10, 12, styles.primarySymbol));
    }
    if (tc && cd) {
      children.push(makeCodePointLabel(c, 25, 27, styles.primarySymbol));
    }
    if (isDead(a)) {
      children.push(makeDeadLabel(a, 10, 27, styles.secondarySymbol));
    }
    if (isDead(b)) {
      children.push(makeDeadLabel(b, 10, 12, styles.secondarySymbol));
    }
    if (isDead(c)) {
      children.push(makeDeadLabel(c, 25, 27, styles.secondarySymbol));
    }
    if (isDead(d)) {
      children.push(makeDeadLabel(d, 25, 12, styles.secondarySymbol));
    }
    if (isLigature(a)) {
      children.push(makeLigatureLabel(a, 10, 27, styles.secondarySymbol));
    }
    if (isLigature(b)) {
      children.push(makeLigatureLabel(b, 10, 12, styles.secondarySymbol));
    }
    if (isLigature(c)) {
      children.push(makeLigatureLabel(c, 25, 27, styles.secondarySymbol));
    }
    if (isLigature(d)) {
      children.push(makeLigatureLabel(d, 25, 12, styles.secondarySymbol));
    }
    if (layerKey != null) {
      if (layerKey.label != null && !hasBaseSymbol) {
        const labelY = layerKey.hold != null ? 13 : h / 2;
        children.push(
          makeLabel(
            {
              text: layerKey.label,
              pos: [w / 2, labelY],
              align: ["m", "m"],
            },
            styles.secondarySymbol,
          ),
        );
      }
      if (layerKey.hold != null) {
        const hasBottomLeft = ta && !ab && a !== 0x0020;
        children.push(
          makeLabel(
            {
              text: layerKey.hold,
              pos: hasBottomLeft ? [w - 3, h - 6] : [w / 2, h - 6],
              align: hasBottomLeft ? ["e", "m"] : ["m", "m"],
            },
            styles.holdSymbol,
          ),
        );
      }
    }
  }
  const zoneClassName = zoneClassNameOf(shape);
  const accentClassName = accentClassNameOf(layerKey?.accent ?? null);
  const isActivator = !isOverlay && layerKey?.activatesLayer != null;
  const isInactive = isOverlay && layerKey == null;
  const transform =
    shape.rotate !== 0
      ? `rotate(${shape.rotate} ${(shape.rx ?? shape.x) * keySize} ${(shape.ry ?? shape.y) * keySize})`
      : undefined;

  function KeyComponent({
    depressed,
    toggled,
    showColors,
    ...props
  }: KeyProps): ReactNode {
    const svg = (
      <svg
        {...props}
        className={clsx(
          styles.key,
          depressed && styles.depressedKey,
          toggled && styles.toggledKey,
          showColors && !isOverlay && zoneClassName,
          accentClassName &&
            (isOverlay || isActivator || !showColors) &&
            accentClassName,
          isActivator && styles.layerActivator,
          isInactive && styles.inactiveLayerKey,
        )}
        x={x}
        y={y}
        width={w}
        height={h}
        data-key={id}
      >
        {...children}
      </svg>
    );
    if (transform != null) {
      return <g transform={transform}>{svg}</g>;
    }
    return svg;
  }
  KeyComponent.displayName = `Key[${id}]`;
  return memo(KeyComponent);

  function makeCodePointLabel(
    codePoint: CodePoint,
    x: number,
    y: number,
    className: ClassName,
  ): ReactNode {
    switch (codePoint) {
      case /* SPACE */ 0x0020:
      case /* NO-BREAK SPACE */ 0x00a0:
      case /* NARROW NO-BREAK SPACE */ 0x202f:
        return null;
    }
    return makeLabel(
      {
        text: letterName(codePoint),
        pos: [x, y],
        align: ["m", "m"],
      },
      className,
    );
  }

  function makeDeadLabel(
    { dead }: DeadCharacter,
    x: number,
    y: number,
    className: ClassName,
  ): ReactNode {
    return makeLabel(
      {
        text: isDiacritic(dead)
          ? String.fromCodePoint(/* DOTTED CIRCLE */ 0x25cc, dead)
          : String.fromCodePoint(dead),
        pos: [x, y],
        align: ["m", "m"],
      },
      clsx(className, styles.deadSymbol),
    );
  }

  function makeLigatureLabel(
    { ligature }: LigatureCharacter,
    x: number,
    y: number,
    className: ClassName,
  ): ReactNode {
    return makeLabel(
      {
        text: ligature,
        pos: [x, y],
        align: ["m", "m"],
      },
      clsx(className, styles.ligatureSymbol),
    );
  }
}

function makeLabel(label: LabelShape, className: ClassName = null): ReactNode {
  const { text, pos = [10, 20], align = ["s", "m"] } = label;
  const [x, y] = pos;
  const [ha, va] = align;
  let textAnchor: "start" | "middle" | "end";
  switch (ha) {
    case "s":
      textAnchor = "start";
      break;
    case "m":
      textAnchor = "middle";
      break;
    case "e":
      textAnchor = "end";
      break;
  }
  let dominantBaseline: "text-after-edge" | "middle" | "text-before-edge";
  switch (va) {
    case "b":
      dominantBaseline = "text-after-edge";
      break;
    case "m":
      dominantBaseline = "middle";
      break;
    case "t":
      dominantBaseline = "text-before-edge";
      break;
  }
  return (
    <text
      className={clsx(styles.symbol, className)}
      x={x}
      y={y}
      textAnchor={textAnchor}
      dominantBaseline={dominantBaseline}
      direction="ltr"
    >
      {text}
    </text>
  );
}

function zoneClassNameOf(shape: KeyShape): string | null {
  return clsx(handClassNameOf(shape), fingerClassNameOf(shape));
}

function handClassNameOf({ hand }: KeyShape): string | null {
  switch (hand) {
    case "left":
      return styles.handLeft;
    case "right":
      return styles.handRight;
  }
  return null;
}

function fingerClassNameOf({ finger }: KeyShape): string | null {
  switch (finger) {
    case "pinky":
      return styles.fingerPinky;
    case "ring":
      return styles.fingerRing;
    case "middle":
      return styles.fingerMiddle;
    case "leftIndex":
      return styles.fingerLeftIndex;
    case "rightIndex":
      return styles.fingerRightIndex;
    case "thumb":
      return styles.fingerThumb;
    default:
      return null;
  }
}

function accentClassNameOf(accent: LayerAccent | null): string | null {
  switch (accent) {
    case "layer":
      return styles.accentLayer;
    case "lower":
      return styles.accentLower;
    case "shift":
      return styles.accentShift;
    case "ctrl":
      return styles.accentCtrl;
    case "alt":
      return styles.accentAlt;
    case "gui":
      return styles.accentGui;
    case "bracket":
      return styles.accentBracket;
    case "operator":
      return styles.accentOperator;
    case "punctuation":
      return styles.accentPunctuation;
    case "quote":
      return styles.accentQuote;
    case "number":
      return styles.accentNumber;
    case "nav":
      return styles.accentNav;
    case "muted":
      return styles.accentMuted;
    default:
      return null;
  }
}
