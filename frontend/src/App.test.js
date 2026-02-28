import React from 'react';
import { render, screen, fireEvent, waitFor } from '@testing-library/react';
import App from './App';

jest.mock('react-markdown', () => {
  return function MockReactMarkdown({ children }) {
    return <div data-testid="markdown">{children}</div>;
  };
});

describe('App Component', () => {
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
    const button = screen.getByText('Convert to Markdown');
    expect(button).toBeInTheDocument();
  });

  test('button is disabled when no file selected', () => {
    render(<App />);
    const button = screen.getByText('Convert to Markdown');
    expect(button).toBeDisabled();
  });

  test('button becomes enabled when file is selected', () => {
    render(<App />);
    const fileInput = document.querySelector('input[type="file"]');
    const button = screen.getByText('Convert to Markdown');
    
    const file = new File(['content'], 'test.txt', { type: 'text/plain' });
    fireEvent.change(fileInput, { target: { files: [file] } });
    
    expect(button).not.toBeDisabled();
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

  test('clears error when new file is selected', async () => {
    render(<App />);
    const button = screen.getByText('Convert to Markdown');
    const form = button.closest('form');
    const fileInput = document.querySelector('input[type="file"]');
    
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

  test('shows loading state during conversion', async () => {
    global.fetch.mockImplementation(() => new Promise(() => {}));
    
    render(<App />);
    const button = screen.getByText('Convert to Markdown');
    const form = button.closest('form');
    const fileInput = document.querySelector('input[type="file"]');
    
    const file = new File(['content'], 'test.txt', { type: 'text/plain' });
    fireEvent.change(fileInput, { target: { files: [file] } });
    fireEvent.submit(form);
    
    await waitFor(() => {
      expect(screen.getByText('Converting...')).toBeInTheDocument();
    });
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
    const fileInput = document.querySelector('input[type="file"]');
    
    const file = new File(['content'], 'test.txt', { type: 'text/plain' });
    fireEvent.change(fileInput, { target: { files: [file] } });
    fireEvent.submit(form);
    
    await waitFor(() => {
      expect(screen.getByText('Converted Markdown:')).toBeInTheDocument();
      expect(screen.getByText('# Test Markdown')).toBeInTheDocument();
    });
  });

  test('shows error message on failed conversion', async () => {
    global.fetch.mockImplementation(() =>
      Promise.reject(new Error('Network error'))
    );
    
    render(<App />);
    const button = screen.getByText('Convert to Markdown');
    const form = button.closest('form');
    const fileInput = document.querySelector('input[type="file"]');
    
    const file = new File(['content'], 'test.txt', { type: 'text/plain' });
    fireEvent.change(fileInput, { target: { files: [file] } });
    fireEvent.submit(form);
    
    await waitFor(() => {
      expect(screen.getByText('Network error')).toBeInTheDocument();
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
    const fileInput = document.querySelector('input[type="file"]');
    
    const file1 = new File(['content1'], 'test1.txt', { type: 'text/plain' });
    fireEvent.change(fileInput, { target: { files: [file1] } });
    fireEvent.submit(form);
    
    await waitFor(() => {
      expect(screen.getByText('# Old Markdown')).toBeInTheDocument();
    });
    
    const file2 = new File(['content2'], 'test2.txt', { type: 'text/plain' });
    fireEvent.change(fileInput, { target: { files: [file2] } });
    
    await waitFor(() => {
      expect(screen.queryByText('# Old Markdown')).not.toBeInTheDocument();
    });
  });
});
