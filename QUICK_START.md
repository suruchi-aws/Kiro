# CSV Parser - Quick Start Guide

## Installation

No installation required! Just copy `csv_parser.py` to your project.

## 5-Minute Quick Start

### 1. Command Line Usage

```bash
# Parse any CSV file
python csv_parser.py your_file.csv

# Parse tab-separated file
python csv_parser.py data.tsv '\t'

# Parse pipe-separated file
python csv_parser.py data.txt '|'
```

### 2. Basic Python Usage

```python
from csv_parser import CSVParser

# Parse a CSV file
parser = CSVParser('data.csv')
data = parser.parse()

# Access the data
for row in data:
    print(row['column_name'])
```

### 3. Filter Data

```python
from csv_parser import CSVParser

parser = CSVParser('employees.csv')
parser.parse()

# Get employees older than 30
filtered = parser.filter_rows(lambda row: int(row['age']) > 30)
```

### 4. Select Columns

```python
from csv_parser import CSVParser

parser = CSVParser('employees.csv')
parser.parse()

# Get only name and email
contacts = parser.select_columns(['name', 'email'])
```

### 5. Get Summary Info

```python
from csv_parser import CSVParser

parser = CSVParser('data.csv')
parser.parse()

# Print summary
summary = parser.summary()
print(f"Rows: {summary['row_count']}")
print(f"Columns: {summary['column_count']}")
```

## Common Use Cases

### Parse CSV with Custom Delimiter

```python
parser = CSVParser('data.tsv', delimiter='\t')
data = parser.parse()
```

### Parse CSV Without Header

```python
parser = CSVParser('data.csv', has_header=False)
data = parser.parse()
# Columns will be named: col_0, col_1, col_2, etc.
```

### Handle Different Encodings

```python
parser = CSVParser('data.csv', encoding='latin-1')
data = parser.parse()
```

### Error Handling

```python
from csv_parser import CSVParser, CSVParserError

try:
    parser = CSVParser('data.csv')
    data = parser.parse()
except CSVParserError as e:
    print(f"Error: {e}")
```

## Run Examples

```bash
# Run comprehensive test suite
python test_csv_parser.py

# Run advanced usage examples
python example_usage.py
```

## Key Features

✅ **Flexible** - Supports any delimiter and quote character
✅ **Robust** - Comprehensive error handling
✅ **Simple** - Clean, intuitive API
✅ **Complete** - Filtering, column selection, multiple output formats
✅ **Well-tested** - 12 automated tests included
✅ **Documented** - Extensive examples and documentation

## Files Included

- `csv_parser.py` - Main parser module
- `test_csv_parser.py` - Automated test suite
- `example_usage.py` - Advanced usage examples
- `sample_data.csv` - Sample data file
- `complex_data.csv` - Complex CSV with quoted fields
- `README.md` - Complete documentation
- `QUICK_START.md` - This file

## Need Help?

Check `README.md` for complete documentation and API reference.
Run `python csv_parser.py` to see usage information.
