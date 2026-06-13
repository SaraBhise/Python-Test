my_dict = {'Name': 'Sara''80'}
my_dict = {'Name': 'Zara''68'}
my_dict = {'Name': 'Ira''59'}
my_dict = {'Name': 'Alice''78'}
my_dict = {'Name': 'Luci''80'}
total = 0
for score in students.values():
    total += score
average = total / len(students)
print("Class Average:", average)
highest_student = max(students, key=students.get)
lowest_student = min(students, key=students.get)
print("Highest Score:", 