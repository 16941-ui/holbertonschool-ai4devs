def calculate_average_scores(student_records):
    """Calculates the average score for each student."""
    averages = {}
    
    for student, scores in student_records.items():
        if len(scores) == 0:
            averages[student] = 0.0
            continue
        total = 0
        for score in scores:
            total += score
        avg = total / len(scores)
        averages[student] = round(avg, 2)
        
    return averages

if __name__ == "__main__":
    records = {
        "Alice": [90, 85, 92],
        "Bob": [],
        "Charlie": [78, 81, 74]
    }
    result = calculate_average_scores(records)
    assert result == {"Alice": 89.0, "Bob": 0.0, "Charlie": 77.67}
    print(result)
