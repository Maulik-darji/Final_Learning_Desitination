numlist = [10, 20, 30, 40, 50, 10, 20]

seen = set()

for num in numlist:
    if num in seen:
        print("Duplicate Found")
        break
    seen.add(num)
else:
    print("Duplciate Not Found")
    