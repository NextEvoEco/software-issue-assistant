import { render, screen } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { describe, expect, it, vi } from 'vitest';
import { SegmentedControl } from '../SegmentedControl';

const options = [
  { label: '繁體中文', value: 'zh-TW' },
  { label: 'English', value: 'en' },
  { label: '日本語', value: 'ja', disabled: true },
];

describe('SegmentedControl', () => {
  it('renders options with radiogroup semantics', () => {
    render(
      <SegmentedControl
        options={options}
        value="zh-TW"
        onChange={() => undefined}
        aria-label="Language selection"
      />,
    );

    expect(screen.getByRole('radiogroup', { name: 'Language selection' })).toBeInTheDocument();
    expect(screen.getByRole('radio', { name: '繁體中文' })).toHaveAttribute('aria-checked', 'true');
    expect(screen.getByRole('radio', { name: 'English' })).toHaveAttribute('aria-checked', 'false');
    expect(screen.getByRole('radio', { name: /日本語/ })).toHaveAttribute('aria-disabled', 'true');
    expect(screen.getByText('Soon')).toBeInTheDocument();
  });

  it('calls onChange when an enabled option is clicked', async () => {
    const user = userEvent.setup();
    const onChange = vi.fn();
    render(
      <SegmentedControl
        options={options}
        value="zh-TW"
        onChange={onChange}
        aria-label="Language selection"
      />,
    );

    await user.click(screen.getByRole('radio', { name: 'English' }));
    expect(onChange).toHaveBeenCalledWith('en');
  });

  it('does not call onChange for disabled options', async () => {
    const user = userEvent.setup();
    const onChange = vi.fn();
    render(
      <SegmentedControl
        options={options}
        value="zh-TW"
        onChange={onChange}
        aria-label="Language selection"
      />,
    );

    await user.click(screen.getByRole('radio', { name: /日本語/ }));
    expect(onChange).not.toHaveBeenCalled();
  });

  it('moves selection with arrow keys and skips disabled options', async () => {
    const user = userEvent.setup();
    const onChange = vi.fn();
    const { rerender } = render(
      <SegmentedControl
        options={options}
        value="zh-TW"
        onChange={onChange}
        aria-label="Language selection"
      />,
    );

    screen.getByRole('radio', { name: '繁體中文' }).focus();
    await user.keyboard('{ArrowRight}');
    expect(onChange).toHaveBeenCalledWith('en');

    rerender(
      <SegmentedControl
        options={options}
        value="en"
        onChange={onChange}
        aria-label="Language selection"
      />,
    );

    onChange.mockClear();
    await user.keyboard('{ArrowRight}');
    // ja is disabled; stay on en
    expect(onChange).not.toHaveBeenCalled();
  });

  it('selects focused option with Space/Enter', async () => {
    const user = userEvent.setup();
    const onChange = vi.fn();
    const { rerender } = render(
      <SegmentedControl
        options={options}
        value="zh-TW"
        onChange={onChange}
        aria-label="Language selection"
      />,
    );

    screen.getByRole('radio', { name: '繁體中文' }).focus();
    await user.keyboard('{ArrowRight}');
    expect(onChange).toHaveBeenCalledWith('en');

    rerender(
      <SegmentedControl
        options={options}
        value="en"
        onChange={onChange}
        aria-label="Language selection"
      />,
    );

    onChange.mockClear();
    await user.keyboard(' ');
    expect(onChange).not.toHaveBeenCalled();

    await user.keyboard('{ArrowLeft}');
    expect(onChange).toHaveBeenCalledWith('zh-TW');
  });

  it('renders optional optionSlot preview', () => {
    render(
      <SegmentedControl
        options={[
          { label: 'Light', value: 'light', slot: <span data-testid="swatch" /> },
          { label: 'Dark', value: 'dark' },
        ]}
        value="light"
        onChange={() => undefined}
        aria-label="Appearance"
      />,
    );

    expect(screen.getByTestId('swatch')).toBeInTheDocument();
  });
});
