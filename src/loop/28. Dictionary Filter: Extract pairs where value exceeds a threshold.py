threshold = 75

scores = {'Alice': 85, 'Bob': 70, 'Charlie': 95, 'David': 60}

passing_students = {}

for student, score in scores.items():
    if score > threshold:
        passing_students[student] = score

print('Passing Students:', passing_students)
