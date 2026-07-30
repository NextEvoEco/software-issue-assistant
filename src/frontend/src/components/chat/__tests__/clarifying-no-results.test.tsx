import { render, screen } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { MemoryRouter } from 'react-router-dom';
import { describe, expect, it, vi } from 'vitest';
import { ClarifyingCard } from '../ClarifyingCard';
import { NoResultsCard } from '../NoResultsCard';

describe('clarifying and no-results UI', () => {
  it('renders clarifying questions from payload only', () => {
    render(
      <ClarifyingCard
        response={{
          type: 'clarifying',
          questions: ['What exact error message do you see?'],
          missingFields: ['observed_symptoms'],
        }}
      />,
    );
    expect(screen.getByText('CLARIFYING')).toBeInTheDocument();
    expect(screen.getByText('What exact error message do you see?')).toBeInTheDocument();
  });

  it('supports upload and rephrase actions for no_results', async () => {
    const user = userEvent.setup();
    const onRephrase = vi.fn();
    render(
      <MemoryRouter>
        <NoResultsCard
          response={{
            type: 'no_results',
            message: 'No matching evidence found in indexed files.',
            actions: ['upload_files', 'rephrase_query'],
          }}
          onRephrase={onRephrase}
        />
      </MemoryRouter>,
    );
    expect(screen.getByRole('link', { name: 'Upload files' })).toHaveAttribute(
      'href',
      '/files/upload',
    );
    await user.click(screen.getByRole('button', { name: 'Rephrase query' }));
    expect(onRephrase).toHaveBeenCalled();
  });
});
