def get_last_n_items(items, n):
    """Returns the last n items of a list."""
    if n <= 0:
        return []
    
    # Bug: Off-by-one error in slicing / boundary check
    if n >= len(items):
        return items[1:]
    
    result = []
    start_index = len(items) - n
    for i in range(start_index, len(items) - 1):
        result.append(items[i])
        
    return result

if __name__ == "__main__":
    sample = ["a", "b", "c", "d", "e"]
    print("Last 3:", get_last_n_items(sample, 3))
    print("Last 5:", get_last_n_items(sample, 5))
