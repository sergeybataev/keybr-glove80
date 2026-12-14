import {
  keyboardProps,
  type KeyId,
  type LayerId,
  useKeyboard,
} from "@keybr/keyboard";
import {
  flatten,
  HeatmapLayer,
  KeyLayer,
  LayerBar,
  PointersLayer,
  TransitionsLayer,
  VirtualKeyboard,
  ZonesLayer,
} from "@keybr/keyboard-ui";
import { useSettings } from "@keybr/settings";
import { type CodePoint } from "@keybr/unicode";
import { withDeferred } from "@keybr/widget";
import { memo, type ReactNode, useCallback, useState } from "react";
import { type LastLesson } from "./state/index.ts";

export const KeyboardPresenter = memo(function KeyboardPresenter({
  focus,
  depressedKeys,
  toggledKeys,
  suffix,
  lastLesson,
}: {
  readonly focus: boolean;
  readonly depressedKeys: readonly string[];
  readonly toggledKeys: readonly string[];
  readonly suffix: readonly CodePoint[];
  readonly lastLesson: LastLesson | null;
}): ReactNode {
  const { settings } = useSettings();
  const keyboard = useKeyboard();
  const colors = settings.get(keyboardProps.colors);
  const pointers = settings.get(keyboardProps.pointers);
  const [hintedLayerId, setHintedLayerId] = useState<LayerId | null>(null);
  const [pinnedLayerId, setPinnedLayerId] = useState<LayerId | null>(null);
  const [hoveredLayerId, setHoveredLayerId] = useState<LayerId | null>(null);

  const hasLayers = keyboard.layers.length > 0;
  const activeLayerId = hasLayers
    ? (hoveredLayerId ?? pinnedLayerId ?? hintedLayerId ?? "base")
    : null;

  const handleKeyHoverIn = useCallback(
    (key: KeyId) => {
      if (!hasLayers) {
        return;
      }
      const layer = keyboard.getLayerForTrigger(key);
      if (layer != null) {
        setHoveredLayerId(layer.id);
      }
    },
    [hasLayers, keyboard],
  );

  const handleKeyHoverOut = useCallback(
    (key: KeyId) => {
      if (!hasLayers) {
        return;
      }
      const layer = keyboard.getLayerForTrigger(key);
      if (layer != null) {
        setHoveredLayerId((prev) => (prev === layer.id ? null : prev));
      }
    },
    [hasLayers, keyboard],
  );

  const handleKeyClick = useCallback(
    (key: KeyId) => {
      if (!hasLayers) {
        return;
      }
      const layer = keyboard.getLayerForTrigger(key);
      if (layer != null) {
        setPinnedLayerId((prev) => (prev === layer.id ? null : layer.id));
      }
    },
    [hasLayers, keyboard],
  );

  return (
    <div>
      <VirtualKeyboard
        keyboard={keyboard}
        height={hasLayers ? "22rem" : "16rem"}
      >
        <KeyLayer
          depressedKeys={depressedKeys}
          toggledKeys={toggledKeys}
          showColors={colors}
          activeLayerId={activeLayerId}
          onKeyHoverIn={hasLayers ? handleKeyHoverIn : undefined}
          onKeyHoverOut={hasLayers ? handleKeyHoverOut : undefined}
          onKeyClick={hasLayers ? handleKeyClick : undefined}
        />
        {focus && pointers && (
          <PointersLayer
            suffix={suffix}
            onActiveLayerChange={hasLayers ? setHintedLayerId : undefined}
          />
        )}
        {focus && lastLesson && (
          <HeatmapLayer histogram={flatten(lastLesson.misses)} modifier="m" />
        )}
        {focus && lastLesson && (
          <HeatmapLayer histogram={flatten(lastLesson.hits)} modifier="h" />
        )}
        {focus && lastLesson && (
          <TransitionsLayer histogram={lastLesson.misses2} modifier="m" />
        )}
        {focus && lastLesson && (
          <TransitionsLayer histogram={lastLesson.hits2} modifier="h" />
        )}
        {focus || <ZonesLayer />}
      </VirtualKeyboard>
      {hasLayers && (
        <LayerBar
          keyboard={keyboard}
          pinnedLayerId={pinnedLayerId}
          activeLayerId={activeLayerId}
          onSelectLayer={setPinnedLayerId}
          onHoverLayer={setHoveredLayerId}
        />
      )}
    </div>
  );
});

export const DeferredKeyboardPresenter = withDeferred(KeyboardPresenter);
