n = int(input("Enter number of strings: "))

strings = []

for i in range(n):
    s = input("Enter string: ")
    strings.append(s)

upper_list = [s.upper() for s in strings]

print("Original List:", strings)
print("Uppercase List:", upper_list)
