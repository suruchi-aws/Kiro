# CSV Parser

A flexible Python utility for parsing CSV files with support for various formats, custom delimiters, and data manipulation operations.

## Features

- ✅ Read and parse CSV files with various formats
- ✅ Support for custom delimiters (comma, tab, pipe, etc.)
- ✅ Handle quoted fields and special characters
- ✅ Automatic header detection and processing
- ✅ Comprehensive error handling for invalid files or malformed data
- ✅ Filter rows based on custom conditions
- ✅ Select specific columns from parsed data
- ✅ Multiple output formats (dict list, list of lists)
- ✅ File validation and encoding support
- ✅ Detailed summary information

## Installation

No external dependencies required - uses Python's built-in `csv` module.

Requirements:
- Python 3.6 or higher

## Usage

### Basic Usage

```python
from csv_parser import CSVParser

# Parse a CSV file
parser = CSVParser('data.csv')
data = parser.parse()

# Display summary
summary = parser.summary()
print(f"Rows: {summary['row_count']}, Columns: {summary['column_count']}")

# Access the data
for row in data:
    print(row)
```

### Command Line Usage

```bash
# Parse a comma-separated CSV file
python csv_parser.py data.csv

# Parse a tab-separated file
python csv_parser.py data.tsv '\t'

# Parse a pipe-separated file
python csv_parser.py data.txt '|'
```

### Custom Delimiter and Options

```python
from csv_parser import CSVParser

# Tab-separated values
parser = CSVParser('data.tsv', delimiter='\t')
data = parser.parse()

# Custom delimiter and quote character
parser = CSVParser(
    'data.csv',
    delimiter=';',
    quotechar="'",
    encoding='utf-8',
    has_header=True
)
data = parser.parse()

# CSV without header row
parser = CSVParser('data.csv', has_header=False)
data = parser.parse()
```

### Filtering Rows

```python
from csv_parser import CSVParser

parser = CSVParser('employees.csv')
parser.parse()

# Filter rows where age is greater than 25
filtered = parser.filter_rows(lambda row: int(row.get('age', 0)) > 25)

# Filter rows where department is 'Engineering'
engineers = parser.filter_rows(lambda row: row.get('department') == 'Engineering')

# Complex filter with multiple conditions
results = parser.filter_rows(
    lambda row: int(row.get('age', 0)) > 25 and row.get('status') == 'active'
)
```

### Selecting Columns

```python
from csv_parser import CSVParser

parser = CSVParser('employees.csv')
parser.parse()

# Select specific columns
subset = parser.select_columns(['name', 'email', 'department'])

for row in subset:
    print(row)
# Output: {'name': 'John', 'email': 'john@example.com', 'department': 'IT'}
```

### Different Output Formats

```python
from csv_parser import CSVParser

parser = CSVParser('data.csv')
parser.parse()

# As list of dictionaries (default)
dict_data = parser.to_dict_list()

# As list of lists (with header)
list_data = parser.to_list_of_lists(include_header=True)

# As list of lists (without header)
list_data_no_header = parser.to_list_of_lists(include_header=False)
```

### Getting Metadata

```python
from csv_parser import CSVParser

parser = CSVParser('data.csv')
parser.parse()

# Get headers
headers = parser.get_headers()
print(f"Columns: {headers}")

# Get row and column counts
print(f"Rows: {parser.get_row_count()}")
print(f"Columns: {parser.get_column_count()}")

# Get complete summary
summary = parser.summary()
print(summary)
```

## Error Handling

The parser includes comprehensive error handling:

```python
from csv_parser import CSVParser, CSVParserError

try:
    parser = CSVParser('data.csv')
    data = parser.parse()
except CSVParserError as e:
    print(f"Error parsing CSV: {e}")
```

Common errors handled:
- File not found
- File not readable
- Encoding errors
- Malformed CSV data
- Empty files
- Invalid column selections
- Filter condition errors

## Examples

### Example 1: Basic CSV Parsing

```python
from csv_parser import CSVParser

# Sample CSV file: employees.csv
# name,age,department,salary
# John Doe,30,Engineering,75000
# Jane Smith,28,Marketing,65000
# Bob Johnson,35,Engineering,80000

parser = CSVParser('employees.csv')
data = parser.parse()

print(f"Total employees: {parser.get_row_count()}")
for employee in data:
    print(f"{employee['name']} works in {employee['department']}")
```

### Example 2: Filtering and Column Selection

```python
from csv_parser import CSVParser

parser = CSVParser('employees.csv')
parser.parse()

# Get all engineers
engineers = parser.filter_rows(lambda row: row['department'] == 'Engineering')

# Select only name and salary columns from engineers
engineer_salaries = parser.select_columns(['name', 'salary'])

for eng in engineer_salaries:
    if int(eng.get('salary', 0)) > 70000:
        print(f"{eng['name']}: ${eng['salary']}")
```

### Example 3: Handling Different Formats

```python
from csv_parser import CSVParser, CSVParserError

files = [
    ('data.csv', ','),
    ('data.tsv', '\t'),
    ('data.txt', '|'),
]

for file_path, delimiter in files:
    try:
        parser = CSVParser(file_path, delimiter=delimiter)
        data = parser.parse()
        print(f"Successfully parsed {file_path}: {len(data)} rows")
    except CSVParserError as e:
        print(f"Failed to parse {file_path}: {e}")
```

### Example 4: Working with Non-Standard Encodings

```python
from csv_parser import CSVParser, CSVParserError

# Try different encodings
encodings = ['utf-8', 'latin-1', 'cp1252']

for encoding in encodings:
    try:
        parser = CSVParser('data.csv', encoding=encoding)
        data = parser.parse()
        print(f"Successfully parsed with {encoding} encoding")
        break
    except CSVParserError as e:
        print(f"Failed with {encoding}: {e}")
        continue
```

## API Reference

### CSVParser Class

#### Constructor

```python
CSVParser(file_path, delimiter=',', quotechar='"', encoding='utf-8', has_header=True)
```

**Parameters:**
- `file_path` (str): Path to the CSV file
- `delimiter` (str): Field separator character (default: ',')
- `quotechar` (str): Quote character for fields (default: '"')
- `encoding` (str): File encoding (default: 'utf-8')
- `has_header` (bool): Whether first row contains headers (default: True)

#### Methods

**`parse() -> List[Dict[str, Any]]`**
- Parse the CSV file and return structured data
- Returns: List of dictionaries representing rows
- Raises: CSVParserError on parsing failure

**`get_headers() -> Optional[List[str]]`**
- Get column headers
- Returns: List of header names

**`get_data() -> List[Dict[str, Any]]`**
- Get parsed data
- Returns: List of row dictionaries

**`filter_rows(condition: Callable) -> List[Dict[str, Any]]`**
- Filter rows based on a condition function
- Parameters: condition function that returns bool
- Returns: Filtered list of rows

**`select_columns(columns: List[str]) -> List[Dict[str, Any]]`**
- Select specific columns
- Parameters: List of column names
- Returns: Data with only selected columns

**`get_row_count() -> int`**
- Get number of data rows
- Returns: Row count

**`get_column_count() -> int`**
- Get number of columns
- Returns: Column count

**`to_dict_list() -> List[Dict[str, Any]]`**
- Get data as list of dictionaries
- Returns: List of row dictionaries

**`to_list_of_lists(include_header: bool = True) -> List[List[str]]`**
- Convert data to list of lists format
- Parameters: include_header flag
- Returns: List of lists

**`summary() -> Dict[str, Any]`**
- Get summary information
- Returns: Dictionary with metadata

### CSVParserError Exception

Custom exception class for CSV parsing errors.

## Testing

Create a test CSV file to try the parser:

```bash
cat > test.csv << EOF
name,age,department,salary
John Doe,30,Engineering,75000
Jane Smith,28,Marketing,65000
Bob Johnson,35,Engineering,80000
Alice Williams,32,Sales,70000
EOF

python csv_parser.py test.csv
```

## Contributing

Feel free to submit issues, fork the repository, and create pull requests for any improvements.

## License

This project is provided as-is for educational and practical use.
