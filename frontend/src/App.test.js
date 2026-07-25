/**
 * @jest-environment jsdom
 */
jest.mock('react-markdown', () => {
  return () => null;
});

import { render, screen } from '@testing-library/react';
import App from './App';

test('renders upload form', () => {
  const { container } = render(<App />);
  // File input
  const fileInput = container.querySelector('input[type="file"]');
  expect(fileInput).not.toBeNull();

  // Convert button
  const convertButton = screen.queryByRole('button', { name: /convert to markdown/i });
  expect(convertButton).not.toBeNull();

  // Heading
  const heading = screen.queryByRole('heading', { level: 1 });
  expect(heading).not.toBeNull();
  expect(heading.textContent).toMatch(/markdowinifyui/i);
});