# Object Oriented Programming Lab - Bookstore

A Python OOP model for a bookstore with `Book` and `Coffee` classes, including property validation and basic instance behavior.

## Classes

### `Book` (`lib/book.py`)

- **Attributes**:
  - `title`: Required book title passed to `__init__`.
  - `page_count`: Required page count passed to `__init__`, managed via a property.
- **Validation**:
  - `page_count` must be an integer (booleans are rejected). Assigning a non-integer prints `page_count must be an integer` without updating the value.
- **Methods**:
  - `turn_page()`: Prints `Flipping the page...wow, you read fast!`.

### `Coffee` (`lib/coffee.py`)

- **Attributes**:
  - `size`: Required cup size passed to `__init__`, managed via a property.
  - `price`: Required price passed to `__init__`.
- **Validation**:
  - `size` must be `Small`, `Medium`, or `Large`. Assigning any other value prints `size must be Small, Medium, or Large` without updating the value.
- **Methods**:
  - `tip()`: Prints `This coffee is great, here’s a tip!` and increases `price` by `1`.

## Project Structure

```text
.
├── debug.py
├── lib/
│   ├── book.py
│   ├── coffee.py
│   └── testing/
│       ├── book_test.py
│       ├── coffee_test.py
│       └── conftest.py
├── Pipfile
├── Pipfile.lock
├── pytest.ini
└── README.md
```

## Setup

```bash
pipenv install
pipenv shell
```

## Usage

```python
from lib.book import Book
from lib.coffee import Coffee

book = Book("And Then There Were None", 272)
book.turn_page()  # Flipping the page...wow, you read fast!

coffee = Coffee(size="Large", price=3.50)
coffee.tip()      # This coffee is great, here’s a tip!
print(coffee.price)  # 4.5
```

## Running Tests

Run all tests from the repository root (`pytest.ini` configures `pythonpath = . lib`):

```bash
pytest
```

Or run each test suite individually:

```bash
pytest -x lib/testing/book_test.py
pytest -x lib/testing/coffee_test.py
```

## License

See [LICENSE.md](LICENSE.md).
