# toolbox

A small collection of reusable Python utilities.

## Utilities

- `strings.py` — common string helpers (slugify, truncate, camel_to_snake)

## Usage

```python
from strings import slugify, truncate, camel_to_snake

slugify("Hello World!")        # "hello-world"
truncate("long text", 4)       # "long..."
camel_to_snake("camelCase")    # "camel_case"
```

## Running tests

```bash
python -m pytest
```
