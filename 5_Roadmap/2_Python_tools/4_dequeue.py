from collections import deque

# numbers = deque([10, 20, 30, 40])
# print(numbers)

# numbers.append(5)
# numbers.appendleft(10)
# print(numbers)


# numbers.pop(0)
# numbers.popleft()
# print(numbers)

listn = [10, 20, 30, 40]
listn.pop(0)
print(listn)

#code 2
queue = deque([1, 2, 3, 4, 5])
listnew = []

# while queue meaning keep running while loop until queue does not become empty
while queue:
    current = queue.popleft()
    listnew.append(current)
    print(current)
print(listnew)


# code 4 using defaultdict
from collections import defaultdict

queue = deque([1, 2, 3, 4, 5])

removed = defaultdict(list)

while queue:
    current = queue.popleft()
    removed["numbers"].append(current)

# if writing without removed["numbers"] it will print error because removed is dictionary and it expects key under which the value will be stored 

print(removed["numbers"])