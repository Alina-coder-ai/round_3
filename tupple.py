
tupple = ("apple", "banana", "cherry")
print(tupple)
# tupple.append("orange")  # This will raise an error because tuples are immutable
# tupple.insert(1, "grape")  # This will also raise an error for the same reason
# tupple.remove("banana")  # This will also raise an error for the same reason
tupple = tupple + ("orange",) # To add an item, we can create a new tuple
print(tupple)
tuple = tupple[:1] + ("grape",) + tupple[:1] + tupple[2:] # To insert an item, we can create a new tuple
print(tuple)
