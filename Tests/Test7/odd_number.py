numbers = []

for i in range(1, 51):
    numbers.append(i)

odd_numbers = [num for num in numbers if num % 2 != 0]

print("Original List:", numbers)
print("Odd Numbers:", odd_numbers)