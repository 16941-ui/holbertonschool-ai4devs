def calculate_average_scores(student_records):
    """Calculates the average score for each student."""
    averages = {}
    
    for student, scores in student_records.items():
        total = 0
        for score in scores:
            total += score
            
        # Bug: ZeroDivisionError when a student has an empty list of scores
        avg = total / len(scores)
        averages[student] = round(avg, 2)
        
    return averages

if __name__ == "__main__":
    records = {
        "Alice": [90, 85, 92],
        "Bob": [],
        "Charlie": [78, 81, 74]
    }
    print(calculate_average_scores(records))
