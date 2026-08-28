import { useId, type InputHTMLAttributes } from 'react';

export interface TextFieldProps extends Omit<InputHTMLAttributes<HTMLInputElement>, 'className'> {
  label: string;
  hint?: string;
  errorMessage?: string;
}

export function TextField({ label, hint, errorMessage, id, ...rest }: TextFieldProps) {
  const generatedId = useId();
  const fieldId = id ?? generatedId;
  const hintId = `${fieldId}-hint`;
  const message = errorMessage ?? hint;

  return (
    <div className="field">
      <label htmlFor={fieldId}>{label}</label>
      <input
        {...rest}
        id={fieldId}
        className="field__control"
        aria-invalid={errorMessage ? true : undefined}
        aria-describedby={message ? hintId : undefined}
      />
      {message ? (
        <span id={hintId} className={`field__hint${errorMessage ? ' field__hint--error' : ''}`}>
          {message}
        </span>
      ) : null}
    </div>
  );
}
