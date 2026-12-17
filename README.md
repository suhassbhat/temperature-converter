# Temperature Converter

A simple Python command-line tool to convert temperatures between Celsius and Fahrenheit.

## Requirements

- Python 3.6+

## Usage

```bash
python convert.py <number> <unit>
```

### Examples

```bash
python convert.py 100 C   # Output: 212.0 F
python convert.py 212 F   # Output: 100.0 C
python convert.py -40 C   # Output: -40.0 F
```

### Error Handling

```bash
python convert.py abc C   # Error: temperature must be a number.
python convert.py 100 K   # Error: unknown unit 'K'. Use C or F.
python convert.py 100     # Usage: python convert.py <number> <unit>
```

## Run Tests

```bash
python -m unittest test_convert.py
```

Or with verbose output:

```bash
python -m unittest test_convert.py -v
```
