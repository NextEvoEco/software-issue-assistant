import {
  KeyboardEvent,
  ReactNode,
  useCallback,
  useId,
  useMemo,
  useRef,
  useState,
} from 'react';
import clsx from 'clsx';
import styles from './SegmentedControl.module.css';

export interface SegmentedOption {
  label: string;
  value: string;
  disabled?: boolean;
  /** Optional leading preview (e.g. 18×13 theme swatch). */
  slot?: ReactNode;
}

export interface SegmentedControlProps {
  options: SegmentedOption[];
  value: string;
  onChange: (value: string) => void;
  /** Shared leading slot renderer; option.slot takes precedence when present. */
  optionSlot?: (option: SegmentedOption) => ReactNode;
  /** Label shown on disabled options (default: "Soon"). */
  disabledOption?: string;
  /** Accessible name for the radiogroup. */
  'aria-label'?: string;
  'aria-labelledby'?: string;
  className?: string;
}

function nextEnabledIndex(
  options: SegmentedOption[],
  from: number,
  direction: 1 | -1,
): number {
  if (options.length === 0) return from;
  let index = from;
  for (let step = 0; step < options.length; step += 1) {
    index += direction;
    if (index < 0 || index >= options.length) {
      return from;
    }
    if (!options[index]?.disabled) {
      return index;
    }
  }
  return from;
}

export function SegmentedControl({
  options,
  value,
  onChange,
  optionSlot,
  disabledOption = 'Soon',
  'aria-label': ariaLabel,
  'aria-labelledby': ariaLabelledBy,
  className,
}: SegmentedControlProps) {
  const groupId = useId();
  const optionRefs = useRef<Array<HTMLButtonElement | null>>([]);
  const selectedIndex = useMemo(() => {
    const index = options.findIndex((option) => option.value === value);
    return index >= 0 ? index : options.findIndex((option) => !option.disabled);
  }, [options, value]);

  const [focusIndex, setFocusIndex] = useState(() =>
    selectedIndex >= 0 ? selectedIndex : 0,
  );

  const focusOption = useCallback((index: number) => {
    setFocusIndex(index);
    optionRefs.current[index]?.focus();
  }, []);

  const selectIndex = useCallback(
    (index: number) => {
      const option = options[index];
      if (!option || option.disabled) return;
      focusOption(index);
      if (option.value !== value) {
        onChange(option.value);
      }
    },
    [focusOption, onChange, options, value],
  );

  const onKeyDown = (event: KeyboardEvent<HTMLDivElement>) => {
    if (options.length === 0) return;

    if (event.key === 'ArrowRight') {
      event.preventDefault();
      const next = nextEnabledIndex(options, focusIndex, 1);
      selectIndex(next);
      return;
    }

    if (event.key === 'ArrowLeft') {
      event.preventDefault();
      const next = nextEnabledIndex(options, focusIndex, -1);
      selectIndex(next);
      return;
    }

    if (event.key === ' ' || event.key === 'Enter') {
      event.preventDefault();
      selectIndex(focusIndex);
    }
  };

  return (
    <div
      id={groupId}
      role="radiogroup"
      aria-label={ariaLabel}
      aria-labelledby={ariaLabelledBy}
      className={clsx(styles.track, className)}
      onKeyDown={onKeyDown}
    >
      {options.map((option, index) => {
        const selected = option.value === value;
        const leading = option.slot ?? optionSlot?.(option);
        return (
          <button
            key={option.value}
            ref={(node) => {
              optionRefs.current[index] = node;
            }}
            type="button"
            role="radio"
            className={clsx(styles.option, {
              [styles.selected]: selected,
              [styles.disabled]: option.disabled,
            })}
            aria-checked={selected}
            aria-current={selected ? 'true' : undefined}
            aria-disabled={option.disabled || undefined}
            tabIndex={selected ? 0 : -1}
            disabled={option.disabled}
            onClick={() => selectIndex(index)}
            onFocus={() => setFocusIndex(index)}
          >
            {leading ? <span className={styles.slot}>{leading}</span> : null}
            <span className={styles.label}>{option.label}</span>
            {option.disabled ? (
              <span className={styles.soonChip}>{disabledOption}</span>
            ) : null}
          </button>
        );
      })}
    </div>
  );
}

export default SegmentedControl;
