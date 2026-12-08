# templify-core

![templify-core banner](https://raw.githubusercontent.com/aaltatan/templify-core/main/.github/social-preview.png)

`pip install templify-core`, then `import templify`.

The core of [templify](https://github.com/aaltatan/templify-cli): fill Word, text, Markdown, HTML
and JSON templates with data. No CLI or web code here; `templify-cli` and the web app build on it.

| Module | What it does |
|--------|--------------|
| `templify.environment` | The sandboxed Jinja environment with the jinja-types filters, and error hints |
| `templify.writers` | Render a template to a file, picked by extension (`docx`, `txt`, `md`, `html`, `json`) |
| `templify.stores` | Keep records matching a JSON Schema in a `sqlite`, `xlsx`, `json` or `jsonl` file |
| `templify.filters` | The filter rules records can be filtered with |

```python
from pathlib import Path

from templify.writers import write_multiple, writers

template = Path("letter.docx")
writer = writers.create(template)

for path in write_multiple(writer, [{"name": "Rama"}], output_dir=Path("out"), extension="docx"):
    print(path)
```

## License

MIT. See [LICENSE](LICENSE).
