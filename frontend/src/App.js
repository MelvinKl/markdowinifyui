import React, { useState } from 'react';
import './App.css';

function App() {
  const [file, setFile] = useState(null);
  const [markdown, setMarkdown] = useState('');
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  const handleFileChange = (e) => {
    setFile(e.target.files[0]);
    setMarkdown('');
    setError('');
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    if (!file) {
      setError('Please select a file');
      return;
    }

    setLoading(true);
    setError('');

    const formData = new FormData();
    formData.append('file', file);

    try {
      const response = await fetch(`${process.env.REACT_APP_API_URL || ''}/convert`, {
        method: 'POST',
        body: formData,
      });

      if (!response.ok) {
        throw new Error('Failed to convert file');
      }

      const data = await response.json();
      setMarkdown(data.markdown);
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="app">
      <header className="header">
        <h1>MarkdowinifyUI</h1>
        <p className="subtitle">Convert documents to Markdown</p>
      </header>

      <main className="main">
        <form onSubmit={handleSubmit} className="upload-form">
          <label className="file-label" htmlFor="file-input">
            {file ? file.name : 'Choose a file to convert'}
          </label>
          <input
            id="file-input"
            type="file"
            onChange={handleFileChange}
            className="file-input"
            data-testid="file-input"
          />
          <button type="submit" disabled={loading || !file} className="convert-button">
            {loading ? 'Converting…' : 'Convert to Markdown'}
          </button>
        </form>

        {error && <div className="error">{error}</div>}

        {markdown && (
          <div className="result">
            <p className="result-info">Conversion complete</p>
            <button
              type="button"
              className="download-button"
              onClick={() => {
                const blob = new Blob([markdown], { type: 'text/markdown;charset=utf-8' });
                const url = URL.createObjectURL(blob);
                const a = document.createElement('a');
                a.href = url;
                a.download = (file ? file.name.replace(/\.[^.]*$/, '') : 'converted') + '.md';
                document.body.appendChild(a);
                a.click();
                document.body.removeChild(a);
                URL.revokeObjectURL(url);
              }}
            >
              Download .md
            </button>
          </div>
        )}
      </main>
    </div>
  );
}

export default App;
