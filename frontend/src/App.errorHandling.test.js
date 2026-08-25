import React from 'react';
import { render, screen, fireEvent, waitFor } from '@testing-library/react';
import App from './App';

jest.mock('react-markdown');

describe('App error handling', () => {
  beforeEach(() => {
    global.fetch = jest.fn();
  });

  afterEach(() => {
    jest.clearAllMocks();
  });

  test('shows error when no file selected on submit', async () => {
    render(<App />);
    const button = screen.getByText('Convert to Markdown');
    const form = button.closest('form');
    fireEvent.submit(form);

    await waitFor(() => {
      expect(screen.getByText('Please select a file')).toBeInTheDocument();
    });
  });

  test('shows error message on failed conversion', async () => {
    global.fetch.mockImplementation(() =>
      Promise.reject(new Error('Network error'))
    );

    render(<App />);
    const button = screen.getByText('Convert to Markdown');
    const form = button.closest('form');
    const fileInput = screen.getByTestId('file-input');

    const file = new File(['content'], 'test.txt', { type: 'text/plain' });
    fireEvent.change(fileInput, { target: { files: [file] } });
    fireEvent.submit(form);

    await waitFor(() => {
      expect(screen.getByText('Network error')).toBeInTheDocument();
    });
  });

  test('clears error when new file is selected', async () => {
    render(<App />);
    const button = screen.getByText('Convert to Markdown');
    const form = button.closest('form');
    const fileInput = screen.getByTestId('file-input');

    fireEvent.submit(form);

    await waitFor(() => {
      expect(screen.getByText('Please select a file')).toBeInTheDocument();
    });

    const file = new File(['content'], 'test.txt', { type: 'text/plain' });
    fireEvent.change(fileInput, { target: { files: [file] } });

    await waitFor(() => {
      expect(screen.queryByText('Please select a file')).not.toBeInTheDocument();
    });
  });
});
