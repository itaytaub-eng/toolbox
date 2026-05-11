from strings import slugify, truncate, camel_to_snake


def test_slugify_basic():
    assert slugify("Hello World!") == "hello-world"


def test_slugify_extra_spaces():
    assert slugify("  foo   bar  ") == "foo-bar"


def test_truncate_short():
    assert truncate("hi", 10) == "hi"


def test_truncate_long():
    assert truncate("hello world", 5) == "hello..."


def test_camel_to_snake():
    assert camel_to_snake("camelCase") == "camel_case"


def test_camel_to_snake_acronym():
    assert camel_to_snake("HTMLParser") == "html_parser"
