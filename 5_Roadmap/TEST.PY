list1 = ["Apple", "Banana", "Mango", "Guava", "Lichi", "Apple"]
#Removing Duplicate
print("\n\n *** Removing Duplicate ***")
print(set(list1))
unique = list(dict.fromkeys(list1))
print(unique)

print(list(dict.fromkeys(list1)))