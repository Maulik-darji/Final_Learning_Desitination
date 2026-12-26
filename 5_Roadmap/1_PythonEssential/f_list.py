list1 = ["Apple", "Banana", "Mango", "Guava", "Lichi"]

#indexing
print("*** Indexing ***")
print(list1[1])
print(list1.index("Banana"))



#slicing
print("\n\n*** Slicing ***")
print(list1[1:5])
print(list1[1:5:2])



#inserting
print("\n\n *** Inserting ***")
list1.append("Coconut")
print(list1)

list1.insert(1,"Coconut")
print(list1)



#Removing Duplicate
print("\n\n *** Removing Duplicate ***")
print(set(list1))
unique = list(dict.fromkeys(list1))
print(unique)

print(list(dict.fromkeys(list1)))


#Removing or deleteing
print("\n\n *** Removing or Deleting ***")
indexing = 0
list1.pop(indexing)
print(list1)

#printing index
print("\n\n *** Printing Index ***")
indexcheck = (list1.index("Banana"))
list1.pop(indexcheck)
print(list1)

del list1[0]
print(list1)



#Copying the list
print("\n\n ***  Copying List ***")
originalist = [10,20,30,40]
copied = originalist.copy()
copied.append(100)
print(originalist)
print(copied)