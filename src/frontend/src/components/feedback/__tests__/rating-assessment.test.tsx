import { render, screen } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { describe, expect, it, vi } from 'vitest';
import { RatingPanel } from '../RatingPanel';

describe('rating assessment UI', () => {
  it('keeps submit disabled until a rating is chosen', async () => {
    const user = userEvent.setup();
    const onSubmit = vi.fn();
    const onRating = vi.fn();
    render(
      <RatingPanel
        rating={null}
        hoverRating={null}
        tags={[]}
        comment=""
        error={null}
        phase="idle"
        canSubmit={false}
        assessment={null}
        assessmentStatus={null}
        onRating={onRating}
        onHover={vi.fn()}
        onToggleTag={vi.fn()}
        onComment={vi.fn()}
        onSubmit={onSubmit}
      />,
    );

    expect(screen.getByRole('button', { name: 'Submit Feedback' })).toBeDisabled();
    await user.click(screen.getByRole('button', { name: '8 of 10' }));
    expect(onRating).toHaveBeenCalledWith(8);
  });

  it('shows thank-you and assessment states after submit', () => {
    render(
      <RatingPanel
        rating={8}
        hoverRating={null}
        tags={['incomplete']}
        comment="thin"
        error={null}
        phase="submitted"
        canSubmit={false}
        assessment={{
          status: 'success',
          overall: 0.72,
          dimensions: {
            relevance: 0.8,
            accuracy: 0.7,
            completeness: 0.6,
            traceability: 0.75,
            actionability: 0.7,
          },
          notes: 'Grounded overall.',
          error: null,
        }}
        assessmentStatus="success"
        onRating={vi.fn()}
        onHover={vi.fn()}
        onToggleTag={vi.fn()}
        onComment={vi.fn()}
        onSubmit={vi.fn()}
      />,
    );

    expect(screen.getByText(/Thanks/i)).toBeInTheDocument();
    expect(screen.getByTestId('assessment-panel')).toBeInTheDocument();
    expect(screen.getByText('Grounded overall.')).toBeInTheDocument();
    expect(screen.getByLabelText(/Overall 72%/i)).toBeInTheDocument();
  });

  it('shows failure retry for assessment', async () => {
    const user = userEvent.setup();
    const onRetry = vi.fn();
    render(
      <RatingPanel
        rating={5}
        hoverRating={null}
        tags={[]}
        comment=""
        error={null}
        phase="submitted"
        canSubmit={false}
        assessment={{
          status: 'failure',
          overall: null,
          dimensions: {
            relevance: null,
            accuracy: null,
            completeness: null,
            traceability: null,
            actionability: null,
          },
          notes: null,
          error: 'Assessment timed out',
        }}
        assessmentStatus="failure"
        onRating={vi.fn()}
        onHover={vi.fn()}
        onToggleTag={vi.fn()}
        onComment={vi.fn()}
        onSubmit={vi.fn()}
        onRetryAssessment={onRetry}
      />,
    );
    await user.click(screen.getByRole('button', { name: 'Retry assessment' }));
    expect(onRetry).toHaveBeenCalled();
  });
});
