#!/usr/bin/env python3
"""
Advanced usage examples for CSV Parser

This script demonstrates advanced features including filtering,
column selection, and data manipulation.
"""

from csv_parser import CSVParser, CSVParserError


def example_basic_usage():
    """Example 1: Basic parsing and data access."""
    print("\n" + "=" * 60)
    print("Example 1: Basic CSV Parsing")
    print("=" * 60)
    
    parser = CSVParser('sample_data.csv')
    data = parser.parse()
    
    summary = parser.summary()
    print(f"\nFile: {summary['file_path']}")
    print(f"Total rows: {summary['row_count']}")
    print(f"Total columns: {summary['column_count']}")
    print(f"Headers: {', '.join(summary['headers'])}")
    
    print("\nFirst 3 employees:")
    for i, employee in enumerate(data[:3], 1):
        print(f"  {i}. {employee['name']} - {employee['department']}")


def example_filtering():
    """Example 2: Filtering rows based on conditions."""
    print("\n" + "=" * 60)
    print("Example 2: Filtering Rows")
    print("=" * 60)
    
    parser = CSVParser('sample_data.csv')
    parser.parse()
    
    # Filter 1: Age greater than 30
    print("\nEmployees older than 30:")
    older_employees = parser.filter_rows(lambda row: int(row['age']) > 30)
    for emp in older_employees:
        print(f"  - {emp['name']}: {emp['age']} years old")
    
    # Filter 2: Engineering department
    print("\nEngineering department employees:")
    engineers = parser.filter_rows(lambda row: row['department'] == 'Engineering')
    print(f"  Total engineers: {len(engineers)}")
    for eng in engineers:
        print(f"  - {eng['name']}")
    
    # Filter 3: High salary (>70000) and active status
    print("\nHigh-earning active employees (salary > $70,000):")
    high_earners = parser.filter_rows(
        lambda row: int(row['salary']) > 70000 and row['status'] == 'active'
    )
    for emp in high_earners:
        print(f"  - {emp['name']}: ${emp['salary']} ({emp['department']})")


def example_column_selection():
    """Example 3: Selecting specific columns."""
    print("\n" + "=" * 60)
    print("Example 3: Column Selection")
    print("=" * 60)
    
    parser = CSVParser('sample_data.csv')
    parser.parse()
    
    # Select contact information only
    print("\nContact Information (name and email):")
    contacts = parser.select_columns(['name', 'email'])
    for contact in contacts:
        print(f"  - {contact['name']}: {contact['email']}")
    
    # Select financial information
    print("\nSalary Information:")
    salaries = parser.select_columns(['name', 'department', 'salary'])
    for emp in salaries:
        print(f"  - {emp['name']} ({emp['department']}): ${emp['salary']}")


def example_combined_operations():
    """Example 4: Combining filtering and column selection."""
    print("\n" + "=" * 60)
    print("Example 4: Combined Operations")
    print("=" * 60)
    
    parser = CSVParser('sample_data.csv')
    data = parser.parse()
    
    # First, filter to get only active engineers
    engineers = [row for row in data if row['department'] == 'Engineering' and row['status'] == 'active']
    
    print("\nActive Engineers - Contact and Salary Info:")
    for eng in engineers:
        print(f"  - {eng['name']}")
        print(f"    Email: {eng['email']}")
        print(f"    Salary: ${eng['salary']}")
        print()


def example_statistics():
    """Example 5: Computing statistics from parsed data."""
    print("\n" + "=" * 60)
    print("Example 5: Data Statistics")
    print("=" * 60)
    
    parser = CSVParser('sample_data.csv')
    data = parser.parse()
    
    # Calculate average salary
    salaries = [int(row['salary']) for row in data]
    avg_salary = sum(salaries) / len(salaries)
    print(f"\nAverage salary: ${avg_salary:,.2f}")
    
    # Count by department
    print("\nEmployees by department:")
    departments = {}
    for row in data:
        dept = row['department']
        departments[dept] = departments.get(dept, 0) + 1
    
    for dept, count in sorted(departments.items()):
        print(f"  - {dept}: {count} employees")
    
    # Average age
    ages = [int(row['age']) for row in data]
    avg_age = sum(ages) / len(ages)
    print(f"\nAverage age: {avg_age:.1f} years")
    
    # Active vs inactive status
    active_count = sum(1 for row in data if row['status'] == 'active')
    inactive_count = len(data) - active_count
    print(f"\nStatus distribution:")
    print(f"  - Active: {active_count}")
    print(f"  - Inactive: {inactive_count}")


def example_different_formats():
    """Example 6: Handling different CSV formats."""
    print("\n" + "=" * 60)
    print("Example 6: Different CSV Formats")
    print("=" * 60)
    
    # Create a tab-separated file
    import tempfile
    import os
    
    tsv_content = """name\tage\tdepartment
John Smith\t35\tIT
Mary Jones\t28\tHR
Tom Wilson\t42\tFinance"""
    
    temp_dir = tempfile.gettempdir()
    tsv_path = os.path.join(temp_dir, 'data.tsv')
    
    with open(tsv_path, 'w') as f:
        f.write(tsv_content)
    
    try:
        print("\nParsing tab-separated file:")
        parser = CSVParser(tsv_path, delimiter='\t')
        data = parser.parse()
        
        for row in data:
            print(f"  - {row['name']}: {row['department']}")
        
    finally:
        os.remove(tsv_path)
    
    # Create a pipe-separated file
    pipe_content = """product|price|quantity
Widget A|29.99|100
Widget B|39.99|75
Widget C|19.99|150"""
    
    pipe_path = os.path.join(temp_dir, 'data.txt')
    
    with open(pipe_path, 'w') as f:
        f.write(pipe_content)
    
    try:
        print("\nParsing pipe-separated file:")
        parser = CSVParser(pipe_path, delimiter='|')
        data = parser.parse()
        
        for row in data:
            print(f"  - {row['product']}: ${row['price']} (qty: {row['quantity']})")
        
    finally:
        os.remove(pipe_path)


def example_error_handling():
    """Example 7: Proper error handling."""
    print("\n" + "=" * 60)
    print("Example 7: Error Handling")
    print("=" * 60)
    
    # Test 1: Non-existent file
    print("\nTest 1: Handling non-existent file")
    try:
        parser = CSVParser('nonexistent.csv')
        parser.parse()
    except CSVParserError as e:
        print(f"  ✓ Caught expected error: {e}")
    
    # Test 2: Invalid column selection
    print("\nTest 2: Handling invalid column selection")
    try:
        parser = CSVParser('sample_data.csv')
        parser.parse()
        parser.select_columns(['name', 'invalid_column'])
    except CSVParserError as e:
        print(f"  ✓ Caught expected error: {e}")
    
    # Test 3: Filter error handling
    print("\nTest 3: Handling filter errors gracefully")
    try:
        parser = CSVParser('sample_data.csv')
        parser.parse()
        # This will cause an error because 'invalid_field' doesn't exist
        result = parser.filter_rows(lambda row: int(row.get('invalid_field', 0)) > 100)
        print(f"  ✓ Filter executed successfully, found {len(result)} rows")
    except CSVParserError as e:
        print(f"  ✓ Caught filter error: {e}")


def main():
    """Run all examples."""
    print("\n" + "=" * 60)
    print("CSV Parser - Advanced Usage Examples")
    print("=" * 60)
    
    try:
        example_basic_usage()
        example_filtering()
        example_column_selection()
        example_combined_operations()
        example_statistics()
        example_different_formats()
        example_error_handling()
        
        print("\n" + "=" * 60)
        print("All examples completed successfully!")
        print("=" * 60 + "\n")
        
    except Exception as e:
        print(f"\nError running examples: {e}")
        import traceback
        traceback.print_exc()


if __name__ == '__main__':
    main()
