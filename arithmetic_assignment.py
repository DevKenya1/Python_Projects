# Store the values
students = 47
bench_capacity = 5

# Find full benches and students left over
full_benches = students // bench_capacity
left_over = students % bench_capacity

print("Full benches:", full_benches)
print("Students left over:", left_over)

# Check if students are even AND greater than 40
result = students % 2 == 0 and students > 40

print(result)