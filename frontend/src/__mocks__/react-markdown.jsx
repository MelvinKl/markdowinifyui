// Shared mock for react-markdown.
//
// App.js passes the converted markdown string as the `children` prop of
// <ReactMarkdown>. This mock mirrors how the real component turns markdown
// into HTML: lines starting with `# ` become <h1> headings and remaining
// lines are rendered as paragraphs.
function renderMarkdown(content) {
  if (content === undefined || content === null) return null;
  return String(content)
    .split('\n')
    .map((line, i) => {
      const heading = line.match(/^#\s+(.*)$/);
      if (heading) {
        return <h1 key={i}>{heading[1]}</h1>;
      }
      return <p key={i}>{line}</p>;
    });
}

function MockReactMarkdown({ children }) {
  return <div data-testid="markdown">{renderMarkdown(children)}</div>;
}

module.exports = MockReactMarkdown;
