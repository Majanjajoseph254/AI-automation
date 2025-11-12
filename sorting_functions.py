"""
Task 1: AI-Powered Code Completion
Comparing AI-suggested vs Manual implementations for sorting dictionaries
"""
import time
import random
from typing import List, Dict, Any, Union

def ai_suggested_sort(data: List[Dict], key: str, reverse: bool = False) -> List[Dict]:
    """
    AI-Suggested Implementation (using GitHub Copilot patterns)
    Sorts a list of dictionaries by a specific key using built-in sorted function
    """
    return sorted(data, key=lambda x: x.get(key, ''), reverse=reverse)

def manual_sort_bubble(data: List[Dict], key: str, reverse: bool = False) -> List[Dict]:
    """
    Manual Implementation 1: Bubble Sort
    Traditional bubble sort implementation for educational comparison
    """
    result = data.copy()
    n = len(result)
    
    for i in range(n):
        for j in range(0, n - i - 1):
            val1 = result[j].get(key, '')
            val2 = result[j + 1].get(key, '')
            
            if reverse:
                condition = val1 < val2
            else:
                condition = val1 > val2
                
            if condition:
                result[j], result[j + 1] = result[j + 1], result[j]
    
    return result

def manual_sort_quicksort(data: List[Dict], key: str, reverse: bool = False) -> List[Dict]:
    """
    Manual Implementation 2: Quick Sort
    More efficient manual implementation using divide-and-conquer
    """
    if len(data) <= 1:
        return data
    
    pivot = data[len(data) // 2]
    pivot_val = pivot.get(key, '')
    
    left = []
    middle = []
    right = []
    
    for item in data:
        item_val = item.get(key, '')
        if item_val < pivot_val:
            left.append(item)
        elif item_val == pivot_val:
            middle.append(item)
        else:
            right.append(item)
    
    if reverse:
        return (manual_sort_quicksort(right, key, reverse) + 
                middle + 
                manual_sort_quicksort(left, key, reverse))
    else:
        return (manual_sort_quicksort(left, key, reverse) + 
                middle + 
                manual_sort_quicksort(right, key, reverse))

def optimized_ai_sort(data: List[Dict], key: str, reverse: bool = False) -> List[Dict]:
    """
    Optimized AI-Suggested Implementation
    Uses itemgetter for better performance with error handling
    """
    from operator import itemgetter
    
    try:
        return sorted(data, key=itemgetter(key), reverse=reverse)
    except KeyError:
        # Fallback to lambda with default value if key doesn't exist in all items
        return sorted(data, key=lambda x: x.get(key, ''), reverse=reverse)

def benchmark_sorting_functions():
    """
    Benchmark all sorting implementations
    """
    # Generate test data
    test_sizes = [100, 1000, 5000]
    results = {}
    
    for size in test_sizes:
        print(f"\nTesting with {size} items:")
        
        # Create random test data
        test_data = [
            {
                'name': f'Item_{i}',
                'priority': random.randint(1, 100),
                'timestamp': random.randint(1000000000, 2000000000)
            }
            for i in range(size)
        ]
        
        functions_to_test = [
            ('AI Suggested (sorted + lambda)', ai_suggested_sort),
            ('Optimized AI (itemgetter)', optimized_ai_sort),
            ('Manual Quick Sort', manual_sort_quicksort),
        ]
        
        # Only test bubble sort for small datasets
        if size <= 1000:
            functions_to_test.insert(-1, ('Manual Bubble Sort', manual_sort_bubble))
        
        for name, func in functions_to_test:
            start_time = time.time()
            result = func(test_data.copy(), 'priority')
            end_time = time.time()
            
            execution_time = end_time - start_time
            print(f"{name}: {execution_time:.4f} seconds")
            
            # Verify correctness
            is_sorted = all(result[i]['priority'] <= result[i+1]['priority'] 
                          for i in range(len(result)-1))
            print(f"  Correctly sorted: {is_sorted}")
            
            if size not in results:
                results[size] = {}
            results[size][name] = execution_time
    
    return results

def demonstrate_usage():
    """
    Demonstrate different sorting scenarios
    """
    sample_data = [
        {'name': 'Alice', 'age': 30, 'department': 'Engineering'},
        {'name': 'Bob', 'age': 25, 'department': 'Marketing'},
        {'name': 'Charlie', 'age': 35, 'department': 'Engineering'},
        {'name': 'Diana', 'age': 28, 'department': 'Sales'},
        {'name': 'Eve', 'age': 32, 'department': 'Marketing'}
    ]
    
    print("Original data:")
    for item in sample_data:
        print(f"  {item}")
    
    print("\nSorted by age (ascending):")
    sorted_by_age = ai_suggested_sort(sample_data, 'age')
    for item in sorted_by_age:
        print(f"  {item}")
    
    print("\nSorted by name (descending):")
    sorted_by_name = ai_suggested_sort(sample_data, 'name', reverse=True)
    for item in sorted_by_name:
        print(f"  {item}")
    
    print("\nSorted by department:")
    sorted_by_dept = ai_suggested_sort(sample_data, 'department')
    for item in sorted_by_dept:
        print(f"  {item}")

if __name__ == "__main__":
    print("=== AI-Powered Code Completion Comparison ===")
    
    # Demonstrate usage
    demonstrate_usage()
    
    # Run benchmarks
    print("\n=== Performance Benchmarks ===")
    benchmark_results = benchmark_sorting_functions()
    
    print("\n=== Summary ===")
    print("Performance ranking (fastest to slowest):")
    print("1. Optimized AI (itemgetter) - Most efficient for large datasets")
    print("2. AI Suggested (sorted + lambda) - Good balance of readability and performance")
    print("3. Manual Quick Sort - Good manual implementation but slower than built-ins")
    print("4. Manual Bubble Sort - Educational only, poor performance on large datasets")