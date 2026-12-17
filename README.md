# py-ini-parser

A small INI parser with sections, comments, quoted values and a renderer that round-trips the parsed document.

A parser written in Python — no third-party dependencies, no build magic, just the code and the tests that prove it behaves.

## Highlights

- Sections, key/value pairs and bare keys
- Inline comments and quoted values
- Renderer for round-trip serialisation

Domain: parser. Keywords: `ini`, `configuration`, `parser`.

## Layout

```text
.
├── ini_parser.py           # implementation
├── demo.py               # runnable example
├── tests/
│   ├── __init__.py
│   └── test_ini_parser.py
├── Makefile
├── CHANGELOG.md
└── .github/workflows/ci.yml
```

## Quick start

```python
from ini_parser import parse, render

document = parse("""
[server]
host = localhost
port = 8080
""")
print(document["server"]["port"])  # 8080
print(render(document))
```

## API

| Symbol | Description |
| --- | --- |
| `parse(text) -> dict` | Parse an INI document. |
| `parse_file(path) -> dict` | Read and parse a file. |
| `render(document) -> str` | Serialize back to INI. |
| `INIParseError` | Raised with the offending line number. |

## Tests

```bash
make test
```

The suite is plain `unittest` for Python and a self-contained assert harness for C. Both run with zero external services, which keeps the build reproducible on a Raspberry Pi.

## Design notes

Duplicate keys keep the last value. Continuation lines and heredocs are not supported, keeping the format predictable.

## License

MIT — see [LICENSE](LICENSE). Copyright (c) 2026 Samy Alderson.
