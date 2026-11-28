from collections import Counter
list1 = [10, 20, 30, 10, 20, 30, 40, 50]

frequency = {}

for i in list1:
    if i not in frequency:
        frequency[i] = 1
    else:
        frequency[i] +=1 
print(frequency)

#using Counter
countnum = Counter(list1)
print(countnum)


