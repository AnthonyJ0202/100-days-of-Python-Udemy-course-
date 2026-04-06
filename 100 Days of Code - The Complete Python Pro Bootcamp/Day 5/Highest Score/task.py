student_scores = [150, 142, 185, 120, 171, 184, 149, 24, 59, 68, 199, 78, 65, 89, 86, 55, 91, 64, 89]
print(range(1, 10))

max_num = 0
for i in student_scores:
    if i > max_num:
        max_num = i
print(max_num)
print(max(student_scores))