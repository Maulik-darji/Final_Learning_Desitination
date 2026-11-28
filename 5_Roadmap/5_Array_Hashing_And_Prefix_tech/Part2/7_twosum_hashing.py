numbers = [2, 3, 5, 7, 9, 11, 15]

target = 9

seen = set()

for i in numbers:
    needed = target - i

    if needed in seen:
        print("Two numbers: ", i, needed)
        break
    seen.add(i)