import React from 'react';
import { render, screen, fireEvent, waitFor } from '@testing-library/react';
import App from './App';

jest.mock('react-markdown');

describe('App file upload and conversion', () => {
  beforeEach(() => {
    global.fetch = jest.fn();
  });

  afterEach(() => {
    jest.clearAllMocks();
  });

  test('displays markdown after successful conversion', async () => {
    global.fetch.mockImplementation(() =>
      Promise.resolve({
        ok: true,
        json: () => Promise.resolve({ markdown: '# Test Markdown' }),
      })
    );

    render(<App />);
    const button = screen.getByText('Convert to Markdown');
    const form = button.closest('form');
    const fileInput = screen.getByTestId('file-input');

    const file = new File(['content'], 'test.txt', { type: 'text/plain' });
    fireEvent.change(fileInput, { target: { files: [file] } });
    fireEvent.submit(form);

    await waitFor(() => {
      expect(screen.getByText('Converted Markdown:')).toBeInTheDocument();
      // react-markdown renders `# Test Markdown` as an <h1>
      expect(screen.getByRole('heading', { name: 'Test Markdown' })).toBeInTheDocument();
    });
  });

  test('clears previous markdown when new file is selected', async () => {
    global.fetch.mockImplementation(() =>
      Promise.resolve({
        ok: true,
        json: () => Promise.resolve({ markdown: '# Old Markdown' }),
      })
    );

    render(<App />);
    const button = screen.getByText('Convert to Markdown');
    const form = button.closest('form');
    const fileInput = screen.getByTestId('file-input');

    const file1 = new File(['content1'], 'test1.txt', { type: 'text/plain' });
    fireEvent.change(fileInput, { target: { files: [file1] } });
    fireEvent.submit(form);

    await waitFor(() => {
      expect(screen.getByRole('heading', { name: 'Old Markdown' })).toBeInTheDocument();
    });

    const file2 = new File(['content2'], 'test2.txt', { type: 'text/plain' });
    fireEvent.change(fileInput, { target: { files: [file2] } });

    await waitFor(() => {
      expect(screen.queryByRole('heading', { name: 'Old Markdown' })).not.toBeInTheDocument();
    });
  });
});
