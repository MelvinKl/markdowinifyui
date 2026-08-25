import React from 'react';
import { render, screen, fireEvent, waitFor } from '@testing-library/react';
import App from './App';

jest.mock('react-markdown');

describe('App rendering', () => {
  beforeEach(() => {
    global.fetch = jest.fn();
  });

  afterEach(() => {
    jest.clearAllMocks();
  });

  test('renders header correctly', () => {
    render(<App />);
    expect(screen.getByText('MarkdowinifyUI')).toBeInTheDocument();
    expect(screen.getByText('Convert various file formats to Markdown')).toBeInTheDocument();
  });

  test('renders file input and convert button', () => {
    render(<App />);
    expect(screen.getByTestId('file-input')).toBeInTheDocument();
    expect(screen.getByText('Convert to Markdown')).toBeInTheDocument();
  });

  test('button is disabled when no file selected', () => {
    render(<App />);
    const button = screen.getByText('Convert to Markdown');
    expect(button).toBeDisabled();
  });

  test('button becomes enabled when file is selected', () => {
    render(<App />);
    const fileInput = screen.getByTestId('file-input');
    const button = screen.getByText('Convert to Markdown');

    const file = new File(['content'], 'test.txt', { type: 'text/plain' });
    fireEvent.change(fileInput, { target: { files: [file] } });

    expect(button).not.toBeDisabled();
  });

  test('shows loading state during conversion', async () => {
    global.fetch.mockImplementation(() => new Promise(() => {}));

    render(<App />);
    const button = screen.getByText('Convert to Markdown');
    const form = button.closest('form');
    const fileInput = screen.getByTestId('file-input');

    const file = new File(['content'], 'test.txt', { type: 'text/plain' });
    fireEvent.change(fileInput, { target: { files: [file] } });
    fireEvent.submit(form);

    await waitFor(() => {
      expect(screen.getByText('Converting...')).toBeInTheDocument();
    });
  });
});
