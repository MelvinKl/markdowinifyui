import React, { useState } from 'react';
import ReactMarkdown from 'react-markdown';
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
        <p>Convert various file formats to Markdown</p>
      </header>

      <main className="main">
        <form onSubmit={handleSubmit} className="upload-form">
          <input
            type="file"
            onChange={handleFileChange}
            className="file-input"
            data-testid="file-input"
          />
          <button type="submit" disabled={loading || !file} className="convert-button">
            {loading ? 'Converting...' : 'Convert to Markdown'}
          </button>
        </form>

        {error && <div className="error">{error}</div>}

        {markdown && (
          <div className="result">
            <h2>Converted Markdown:</h2>
            <div className="markdown-content">
              <ReactMarkdown>{markdown}</ReactMarkdown>
            </div>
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
              Download as .md
            </button>
          </div>
        )}
      </main>
    </div>
  );
}

export default App;
