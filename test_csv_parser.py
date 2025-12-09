#!/usr/bin/env python3
"""
Test script for CSV Parser

This script demonstrates and tests various features of the CSVParser class.
"""

import os
import tempfile
from csv_parser import CSVParser, CSVParserError


def create_test_csv(content: str, filename: str = 'test.csv') -> str:
    """Create a temporary CSV file with the given content."""
    temp_dir = tempfile.gettempdir()
    file_path = os.path.join(temp_dir, filename)
    with open(file_path, 'w') as f:
        f.write(content)
    return file_path


def test_basic_parsing():
    """Test basic CSV parsing functionality."""
    print("\n=== Test 1: Basic Parsing ===")
    
    content = """name,age,department,salary
John Doe,30,Engineering,75000
Jane Smith,28,Marketing,65000
Bob Johnson,35,Engineering,80000"""
    
    file_path = create_test_csv(content)
    
    try:
        parser = CSVParser(file_path)
        data = parser.parse()
        
        print(f"✓ Parsed {parser.get_row_count()} rows")
        print(f"✓ Found {parser.get_column_count()} columns")
        print(f"✓ Headers: {parser.get_headers()}")
        print(f"✓ First row: {data[0]}")
        
        assert parser.get_row_count() == 3
        assert parser.get_column_count() == 4
        assert data[0]['name'] == 'John Doe'
        
        print("✓ Test passed!")
        
    finally:
        os.remove(file_path)


def test_custom_delimiter():
    """Test parsing with custom delimiter."""
    print("\n=== Test 2: Custom Delimiter (Tab) ===")
    
    content = """name\tage\tdepartment
John\t30\tEngineering
Jane\t28\tMarketing"""
    
    file_path = create_test_csv(content, 'test.tsv')
    
    try:
        parser = CSVParser(file_path, delimiter='\t')
        data = parser.parse()
        
        print(f"✓ Parsed {parser.get_row_count()} rows with tab delimiter")
        print(f"✓ First row: {data[0]}")
        
        assert data[0]['name'] == 'John'
        assert data[0]['age'] == '30'
        
        print("✓ Test passed!")
        
    finally:
        os.remove(file_path)


def test_quoted_fields():
    """Test parsing with quoted fields containing special characters."""
    print("\n=== Test 3: Quoted Fields ===")
    
    content = '''name,description,price
"Widget A","A great product, with features",29.99
"Widget B","Another product with ""quotes""",39.99'''
    
    file_path = create_test_csv(content)
    
    try:
        parser = CSVParser(file_path)
        data = parser.parse()
        
        print(f"✓ Parsed {parser.get_row_count()} rows with quoted fields")
        print(f"✓ Description with comma: {data[0]['description']}")
        
        assert 'with features' in data[0]['description']
        
        print("✓ Test passed!")
        
    finally:
        os.remove(file_path)


def test_filter_rows():
    """Test filtering rows functionality."""
    print("\n=== Test 4: Filter Rows ===")
    
    content = """name,age,department,salary
John Doe,30,Engineering,75000
Jane Smith,28,Marketing,65000
Bob Johnson,35,Engineering,80000
Alice Williams,25,Sales,60000"""
    
    file_path = create_test_csv(content)
    
    try:
        parser = CSVParser(file_path)
        parser.parse()
        
        # Filter by age
        filtered = parser.filter_rows(lambda row: int(row['age']) > 28)
        print(f"✓ Filtered to {len(filtered)} rows where age > 28")
        
        assert len(filtered) == 2
        
        # Filter by department
        engineers = parser.filter_rows(lambda row: row['department'] == 'Engineering')
        print(f"✓ Found {len(engineers)} engineers")
        
        assert len(engineers) == 2
        
        print("✓ Test passed!")
        
    finally:
        os.remove(file_path)


def test_select_columns():
    """Test column selection functionality."""
    print("\n=== Test 5: Select Columns ===")
    
    content = """name,age,department,salary,email
John Doe,30,Engineering,75000,john@example.com
Jane Smith,28,Marketing,65000,jane@example.com"""
    
    file_path = create_test_csv(content)
    
    try:
        parser = CSVParser(file_path)
        parser.parse()
        
        # Select specific columns
        subset = parser.select_columns(['name', 'email'])
        print(f"✓ Selected 2 columns from {parser.get_column_count()} total")
        print(f"✓ First row subset: {subset[0]}")
        
        assert len(subset[0]) == 2
        assert 'name' in subset[0]
        assert 'email' in subset[0]
        assert 'salary' not in subset[0]
        
        print("✓ Test passed!")
        
    finally:
        os.remove(file_path)


def test_no_header():
    """Test parsing CSV without header row."""
    print("\n=== Test 6: CSV Without Header ===")
    
    content = """John,30,Engineering
Jane,28,Marketing
Bob,35,Sales"""
    
    file_path = create_test_csv(content)
    
    try:
        parser = CSVParser(file_path, has_header=False)
        data = parser.parse()
        
        print(f"✓ Parsed {parser.get_row_count()} rows without header")
        print(f"✓ Auto-generated headers: {parser.get_headers()}")
        print(f"✓ First row: {data[0]}")
        
        assert 'col_0' in data[0]
        assert 'col_1' in data[0]
        assert 'col_2' in data[0]
        
        print("✓ Test passed!")
        
    finally:
        os.remove(file_path)


def test_empty_file():
    """Test error handling for empty file."""
    print("\n=== Test 7: Empty File Error Handling ===")
    
    content = ""
    file_path = create_test_csv(content)
    
    try:
        parser = CSVParser(file_path)
        try:
            parser.parse()
            print("✗ Should have raised CSVParserError")
            assert False
        except CSVParserError as e:
            print(f"✓ Correctly raised error: {e}")
            
    finally:
        os.remove(file_path)


def test_file_not_found():
    """Test error handling for non-existent file."""
    print("\n=== Test 8: File Not Found Error Handling ===")
    
    try:
        parser = CSVParser('/nonexistent/file.csv')
        print("✗ Should have raised CSVParserError")
        assert False
    except CSVParserError as e:
        print(f"✓ Correctly raised error: {e}")


def test_invalid_column_selection():
    """Test error handling for invalid column selection."""
    print("\n=== Test 9: Invalid Column Selection Error Handling ===")
    
    content = """name,age,department
John,30,Engineering
Jane,28,Marketing"""
    
    file_path = create_test_csv(content)
    
    try:
        parser = CSVParser(file_path)
        parser.parse()
        
        try:
            parser.select_columns(['name', 'nonexistent_column'])
            print("✗ Should have raised CSVParserError")
            assert False
        except CSVParserError as e:
            print(f"✓ Correctly raised error: {e}")
            
    finally:
        os.remove(file_path)


def test_list_output_format():
    """Test list of lists output format."""
    print("\n=== Test 10: List of Lists Output ===")
    
    content = """name,age,department
John,30,Engineering
Jane,28,Marketing"""
    
    file_path = create_test_csv(content)
    
    try:
        parser = CSVParser(file_path)
        parser.parse()
        
        # With header
        list_data = parser.to_list_of_lists(include_header=True)
        print(f"✓ Converted to list of lists (with header): {len(list_data)} rows")
        print(f"✓ Header row: {list_data[0]}")
        
        assert list_data[0] == ['name', 'age', 'department']
        assert len(list_data) == 3  # header + 2 data rows
        
        # Without header
        list_data_no_header = parser.to_list_of_lists(include_header=False)
        print(f"✓ Converted to list of lists (without header): {len(list_data_no_header)} rows")
        
        assert len(list_data_no_header) == 2  # only data rows
        
        print("✓ Test passed!")
        
    finally:
        os.remove(file_path)


def test_summary():
    """Test summary information."""
    print("\n=== Test 11: Summary Information ===")
    
    content = """name,age,department
John,30,Engineering
Jane,28,Marketing
Bob,35,Sales"""
    
    file_path = create_test_csv(content)
    
    try:
        parser = CSVParser(file_path, delimiter=',')
        parser.parse()
        
        summary = parser.summary()
        print(f"✓ Summary: {summary}")
        
        assert summary['row_count'] == 3
        assert summary['column_count'] == 3
        assert summary['delimiter'] == ','
        assert summary['encoding'] == 'utf-8'
        
        print("✓ Test passed!")
        
    finally:
        os.remove(file_path)


def test_malformed_rows():
    """Test handling of rows with different column counts."""
    print("\n=== Test 12: Malformed Rows (Different Column Counts) ===")
    
    content = """name,age,department
John,30,Engineering
Jane,28
Bob,35,Sales,Extra Field"""
    
    file_path = create_test_csv(content)
    
    try:
        parser = CSVParser(file_path)
        data = parser.parse()
        
        print(f"✓ Parsed {parser.get_row_count()} rows with varying column counts")
        print(f"✓ Row with missing field: {data[1]}")
        print(f"✓ Row with extra field: {data[2]}")
        
        # Row with missing field should be padded with empty string
        assert data[1]['department'] == ''
        
        print("✓ Test passed!")
        
    finally:
        os.remove(file_path)


def run_all_tests():
    """Run all test functions."""
    print("=" * 60)
    print("Running CSV Parser Tests")
    print("=" * 60)
    
    tests = [
        test_basic_parsing,
        test_custom_delimiter,
        test_quoted_fields,
        test_filter_rows,
        test_select_columns,
        test_no_header,
        test_empty_file,
        test_file_not_found,
        test_invalid_column_selection,
        test_list_output_format,
        test_summary,
        test_malformed_rows,
    ]
    
    passed = 0
    failed = 0
    
    for test in tests:
        try:
            test()
            passed += 1
        except Exception as e:
            print(f"✗ Test failed: {e}")
            failed += 1
    
    print("\n" + "=" * 60)
    print(f"Test Results: {passed} passed, {failed} failed")
    print("=" * 60)
    
    return failed == 0


if __name__ == '__main__':
    success = run_all_tests()
    exit(0 if success else 1)
