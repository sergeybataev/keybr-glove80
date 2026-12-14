import { type Keyboard, type KeyShape } from "@keybr/keyboard";
import { type MouseProps, Point, Size } from "@keybr/widget";
import { type ReactNode, type RefObject } from "react";

export const margin = 15;
export const keySize = 40;
export const keyGap = 2;

export const getKeyCenter = (shape: KeyShape): Point => {
  const cx = shape.x * keySize + (shape.w * (keySize - keyGap)) / 2;
  const cy = shape.y * keySize + (shape.h * (keySize - keyGap)) / 2;
  if (shape.rotate !== 0) {
    const rad = (shape.rotate * Math.PI) / 180;
    const rx = (shape.rx ?? shape.x) * keySize;
    const ry = (shape.ry ?? shape.y) * keySize;
    const cos = Math.cos(rad);
    const sin = Math.sin(rad);
    return new Point(
      rx + (cx - rx) * cos - (cy - ry) * sin,
      ry + (cx - rx) * sin + (cy - ry) * cos,
    );
  }
  return new Point(cx, cy);
};

export const getFrameSize = (keyboard: Keyboard): Size => {
  let maxX = 0;
  let maxY = 0;
  for (const shape of keyboard.shapes.values()) {
    const x0 = shape.x * keySize;
    const y0 = shape.y * keySize;
    const x1 = x0 + shape.w * keySize - keyGap;
    const y1 = y0 + shape.h * keySize - keyGap;
    if (shape.rotate !== 0) {
      const rad = (shape.rotate * Math.PI) / 180;
      const rx = (shape.rx ?? shape.x) * keySize;
      const ry = (shape.ry ?? shape.y) * keySize;
      const cos = Math.cos(rad);
      const sin = Math.sin(rad);
      const corners = [
        [x0, y0],
        [x1, y0],
        [x1, y1],
        [x0, y1],
      ] as const;
      for (const [px, py] of corners) {
        const nx = rx + (px - rx) * cos - (py - ry) * sin;
        const ny = ry + (px - rx) * sin + (py - ry) * cos;
        maxX = Math.max(maxX, nx);
        maxY = Math.max(maxY, ny);
      }
    } else {
      maxX = Math.max(maxX, x1);
      maxY = Math.max(maxY, y1);
    }
  }
  return new Size(margin * 2 + maxX, margin * 2 + maxY);
};

export const Surface = ({
  children,
  ref,
  ...props
}: {
  children: ReactNode;
  ref?: RefObject<SVGSVGElement | null>;
} & MouseProps) => {
  return (
    <svg {...props} ref={ref} x={margin} y={margin} overflow="visible">
      {children}
    </svg>
  );
};
