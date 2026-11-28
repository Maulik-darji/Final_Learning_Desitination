numbers = [1, 1, 2, 100, 2, 5, 10, 20, 30, 100]
frequency = {}

for number in numbers:
    frequency[number] = frequency.get(number, 0) + 1

print(frequency)