numbers = [1,2,3,4,5]
numbers.append(6)
print(numbers)


# what if we need to add some numbers somewhere in the middle
# will be having insert method
numbers.insert(0,6)

print(numbers)

# Will be having a method to remove the items as well
numbers.remove(3)
print(numbers)


# if we want to remove all the items in the list will call clear method
# numbers.clear()
print(numbers)


print(1 in numbers) #This returns boolean value

print(len(numbers))  #returns length of the list