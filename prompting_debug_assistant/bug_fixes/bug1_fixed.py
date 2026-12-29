def get_last_n_items(items, n):
    """Returns the last n items of a list."""
    if n <= 0:
        return []
    return items[-n:]

if __name__ == "__main__":
    sample = ["a", "b", "c", "d", "e"]
    assert get_last_n_items(sample, 3) == ["c", "d", "e"]
    assert get_last_n_items(sample, 5) == ["a", "b", "c", "d", "e"]
    assert get_last_n_items(sample, 10) == ["a", "b", "c", "d", "e"]
    assert get_last_n_items(sample, 0) == []
    print("Last 3:", get_last_n_items(sample, 3))
    print("Last 5:", get_last_n_items(sample, 5))
