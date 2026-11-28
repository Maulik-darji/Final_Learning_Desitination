list = [10, 20, 30, 40, 50, 100]

for i in list:
    print(i)

#Linear Scan with finding Element


target = int(input("Enter Target: "))
for i in list:
    if i == target:
        print("Element found at Index: ",list.index(i))
        break
else:
    print("Not Present")

