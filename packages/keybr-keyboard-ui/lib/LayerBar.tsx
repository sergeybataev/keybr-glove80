import { type Keyboard, type LayerId } from "@keybr/keyboard";
import { clsx } from "clsx";
import { memo, type ReactNode } from "react";
import * as styles from "./LayerBar.module.less";

export const LayerBar = memo(function LayerBar({
  keyboard,
  pinnedLayerId,
  activeLayerId,
  onSelectLayer,
  onHoverLayer,
}: {
  readonly keyboard: Keyboard;
  readonly pinnedLayerId: LayerId | null;
  readonly activeLayerId: LayerId | null;
  readonly onSelectLayer: (layerId: LayerId | null) => void;
  readonly onHoverLayer?: (layerId: LayerId | null) => void;
}): ReactNode {
  if (keyboard.layers.length === 0) {
    return null;
  }
  return (
    <div className={styles.bar}>
      <button
        type="button"
        className={clsx(styles.pill, pinnedLayerId == null && styles.active)}
        onClick={() => onSelectLayer(null)}
        onMouseEnter={() => onHoverLayer?.(null)}
      >
        Auto
      </button>
      {keyboard.layers.map((layer) => {
        const isSelected =
          pinnedLayerId === layer.id ||
          (pinnedLayerId == null && activeLayerId === layer.id);
        return (
          <button
            key={layer.id}
            type="button"
            className={clsx(styles.pill, isSelected && styles.active)}
            onClick={() =>
              onSelectLayer(pinnedLayerId === layer.id ? null : layer.id)
            }
            onMouseEnter={() => onHoverLayer?.(layer.id)}
            onMouseLeave={() => onHoverLayer?.(null)}
          >
            {layer.name}
          </button>
        );
      })}
    </div>
  );
});
