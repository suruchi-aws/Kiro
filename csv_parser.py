#!/usr/bin/env python3
"""
CSV Parser - A flexible CSV file parsing utility

This module provides functionality to parse CSV files with various formats,
including custom delimiters and quoted fields. It supports operations like
filtering rows and selecting specific columns.

Example Usage:
    parser = CSVParser('data.csv')
    data = parser.parse()
    
    # Filter rows where age > 25
    filtered = parser.filter_rows(lambda row: int(row.get('age', 0)) > 25)
    
    # Select specific columns
    subset = parser.select_columns(['name', 'email'])
"""

import csv
import os
from typing import List, Dict, Any, Callable, Optional, Union


class CSVParserError(Exception):
    """Custom exception for CSV parsing errors"""
    pass


class CSVParser:
    """
    A flexible CSV parser that handles various CSV formats and provides
    data manipulation capabilities.
    
    Attributes:
        file_path (str): Path to the CSV file
        delimiter (str): Character used to separate fields (default: ',')
        quotechar (str): Character used to quote fields (default: '"')
        encoding (str): File encoding (default: 'utf-8')
        has_header (bool): Whether the CSV file has a header row (default: True)
    """
    
    def __init__(
        self,
        file_path: str,
        delimiter: str = ',',
        quotechar: str = '"',
        encoding: str = 'utf-8',
        has_header: bool = True
    ):
        """
        Initialize the CSV parser.
        
        Args:
            file_path: Path to the CSV file to parse
            delimiter: Character used to separate fields
            quotechar: Character used to quote fields containing special characters
            encoding: Character encoding of the file
            has_header: Whether the first row contains column headers
            
        Raises:
            CSVParserError: If the file does not exist or is not accessible
        """
        self.file_path = file_path
        self.delimiter = delimiter
        self.quotechar = quotechar
        self.encoding = encoding
        self.has_header = has_header
        self._headers: Optional[List[str]] = None
        self._data: List[Dict[str, Any]] = []
        
        self._validate_file()
    
    def _validate_file(self) -> None:
        """
        Validate that the file exists and is readable.
        
        Raises:
            CSVParserError: If file validation fails
        """
        if not os.path.exists(self.file_path):
            raise CSVParserError(f"File not found: {self.file_path}")
        
        if not os.path.isfile(self.file_path):
            raise CSVParserError(f"Path is not a file: {self.file_path}")
        
        if not os.access(self.file_path, os.R_OK):
            raise CSVParserError(f"File is not readable: {self.file_path}")
    
    def parse(self) -> List[Dict[str, Any]]:
        """
        Parse the CSV file and return structured data.
        
        Returns:
            List of dictionaries, where each dictionary represents a row
            with column names as keys
            
        Raises:
            CSVParserError: If parsing fails due to malformed CSV data
        """
        try:
            with open(self.file_path, 'r', encoding=self.encoding, newline='') as csvfile:
                reader = csv.reader(
                    csvfile,
                    delimiter=self.delimiter,
                    quotechar=self.quotechar,
                    skipinitialspace=True
                )
                
                rows = list(reader)
                
                if not rows:
                    raise CSVParserError("CSV file is empty")
                
                if self.has_header:
                    self._headers = rows[0]
                    data_rows = rows[1:]
                else:
                    # Generate default column names: col_0, col_1, etc.
                    if rows:
                        self._headers = [f"col_{i}" for i in range(len(rows[0]))]
                    data_rows = rows
                
                self._data = []
                for row_num, row in enumerate(data_rows, start=2 if self.has_header else 1):
                    if not row or all(cell.strip() == '' for cell in row):
                        # Skip empty rows
                        continue
                    
                    if len(row) != len(self._headers):
                        # Handle rows with different column counts
                        if len(row) > len(self._headers):
                            row = row[:len(self._headers)]
                        else:
                            row.extend([''] * (len(self._headers) - len(row)))
                    
                    row_dict = {header: value.strip() for header, value in zip(self._headers, row)}
                    self._data.append(row_dict)
                
                return self._data
                
        except UnicodeDecodeError as e:
            raise CSVParserError(
                f"Encoding error: Unable to decode file with encoding '{self.encoding}'. "
                f"Try a different encoding. Error: {str(e)}"
            )
        except csv.Error as e:
            raise CSVParserError(f"CSV parsing error: {str(e)}")
        except Exception as e:
            raise CSVParserError(f"Unexpected error while parsing CSV: {str(e)}")
    
    def get_headers(self) -> Optional[List[str]]:
        """
        Get the column headers from the CSV file.
        
        Returns:
            List of header names, or None if parse() hasn't been called yet
        """
        return self._headers
    
    def get_data(self) -> List[Dict[str, Any]]:
        """
        Get the parsed data.
        
        Returns:
            List of dictionaries representing the CSV rows
        """
        return self._data
    
    def filter_rows(
        self,
        condition: Callable[[Dict[str, Any]], bool]
    ) -> List[Dict[str, Any]]:
        """
        Filter rows based on a condition function.
        
        Args:
            condition: A function that takes a row dictionary and returns True
                      if the row should be included in the result
        
        Returns:
            List of dictionaries containing only rows that match the condition
            
        Example:
            # Filter rows where age is greater than 25
            filtered = parser.filter_rows(lambda row: int(row.get('age', 0)) > 25)
        """
        if not self._data:
            raise CSVParserError("No data available. Call parse() first.")
        
        try:
            return [row for row in self._data if condition(row)]
        except Exception as e:
            raise CSVParserError(f"Error applying filter condition: {str(e)}")
    
    def select_columns(self, columns: List[str]) -> List[Dict[str, Any]]:
        """
        Select specific columns from the parsed data.
        
        Args:
            columns: List of column names to include in the result
            
        Returns:
            List of dictionaries containing only the specified columns
            
        Raises:
            CSVParserError: If any specified column doesn't exist
            
        Example:
            subset = parser.select_columns(['name', 'email'])
        """
        if not self._data:
            raise CSVParserError("No data available. Call parse() first.")
        
        if not self._headers:
            raise CSVParserError("No headers available.")
        
        # Validate that all requested columns exist
        invalid_columns = [col for col in columns if col not in self._headers]
        if invalid_columns:
            raise CSVParserError(
                f"Invalid column(s): {', '.join(invalid_columns)}. "
                f"Available columns: {', '.join(self._headers)}"
            )
        
        return [{col: row.get(col, '') for col in columns} for row in self._data]
    
    def get_row_count(self) -> int:
        """
        Get the number of data rows (excluding header).
        
        Returns:
            Number of rows in the parsed data
        """
        return len(self._data)
    
    def get_column_count(self) -> int:
        """
        Get the number of columns.
        
        Returns:
            Number of columns, or 0 if no data has been parsed
        """
        return len(self._headers) if self._headers else 0
    
    def to_dict_list(self) -> List[Dict[str, Any]]:
        """
        Get data as a list of dictionaries (alias for get_data).
        
        Returns:
            List of dictionaries representing the CSV rows
        """
        return self.get_data()
    
    def to_list_of_lists(self, include_header: bool = True) -> List[List[str]]:
        """
        Convert parsed data to a list of lists format.
        
        Args:
            include_header: Whether to include the header row as the first list
            
        Returns:
            List of lists, where each inner list represents a row
        """
        if not self._data:
            raise CSVParserError("No data available. Call parse() first.")
        
        result = []
        
        if include_header and self._headers:
            result.append(self._headers)
        
        for row in self._data:
            if self._headers:
                result.append([row.get(header, '') for header in self._headers])
            else:
                result.append(list(row.values()))
        
        return result
    
    def summary(self) -> Dict[str, Any]:
        """
        Get a summary of the parsed CSV data.
        
        Returns:
            Dictionary containing metadata about the CSV file
        """
        return {
            'file_path': self.file_path,
            'row_count': self.get_row_count(),
            'column_count': self.get_column_count(),
            'headers': self._headers,
            'delimiter': self.delimiter,
            'encoding': self.encoding
        }


def main():
    """
    Example usage of the CSVParser class.
    """
    import sys
    import json
    
    if len(sys.argv) < 2:
        print("Usage: python csv_parser.py <csv_file_path> [delimiter]")
        print("\nExample:")
        print("  python csv_parser.py data.csv")
        print("  python csv_parser.py data.tsv '\\t'")
        sys.exit(1)
    
    file_path = sys.argv[1]
    delimiter = sys.argv[2] if len(sys.argv) > 2 else ','
    
    # Handle common delimiter representations
    if delimiter == '\\t':
        delimiter = '\t'
    elif delimiter == '\\n':
        delimiter = '\n'
    
    try:
        # Create parser and parse the file
        parser = CSVParser(file_path, delimiter=delimiter)
        data = parser.parse()
        
        # Display summary
        summary = parser.summary()
        print("\n=== CSV Summary ===")
        print(f"File: {summary['file_path']}")
        print(f"Rows: {summary['row_count']}")
        print(f"Columns: {summary['column_count']}")
        print(f"Headers: {', '.join(summary['headers']) if summary['headers'] else 'None'}")
        print(f"Delimiter: '{summary['delimiter']}'")
        print(f"Encoding: {summary['encoding']}")
        
        # Display first few rows
        print("\n=== First 5 Rows ===")
        for i, row in enumerate(data[:5], 1):
            print(f"\nRow {i}:")
            print(json.dumps(row, indent=2))
        
        if len(data) > 5:
            print(f"\n... and {len(data) - 5} more rows")
        
    except CSVParserError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"Unexpected error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == '__main__':
    main()
