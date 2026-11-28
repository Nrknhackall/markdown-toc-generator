# Markdown TOC Generator

Generate a nested Markdown table of contents from ATX (`#`) and Setext headings in a local file or standard input. Fenced code examples are ignored. Duplicate heading slugs receive numeric suffixes.

## Requirements

- Python 3.11 or later
- No dependencies or network access

## Usage

```powershell
py markdown_toc_generator.py README.md
Get-Content README.md | py markdown_toc_generator.py -
```

Slug generation lowercases text, removes punctuation and inline Markdown decoration, and preserves Unicode letters and numbers. This is a lightweight GitHub-style anchor generator, not a full CommonMark renderer. Missing or unreadable files return exit code `2`.

## Tests

```powershell
py -3.12 -m unittest discover -s tests -v
py -3.11 -m unittest discover -s tests -v
```

## License

MIT. See [LICENSE](LICENSE).
