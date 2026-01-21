#Built-in Modules
#Python already includes useful modules like random.
import random
print(random.randint(1, 10))  # Random integer between 1–10



#External Modules
#These are installed using pip. Example: colorama
from colorama import Fore, Style
print(Fore.RED + "This is purple" + Style.RESET_ALL)

#Write, Append, Read Modes
# Write to file (overwrite)
with open("file.txt", "w") as file:
  file.write("Hello\n")

# Append to file
with open("file.txt", "a") as file:
  file.write("Another line\n")

# Read file
with open("file.txt", "r") as file:
  print(file.read())

#Cursor Control
with open("file.txt", "r") as file:
    print(file.tell())      # Current position
    file.seek(10)           # Move to 10 index
    print(file.read())

 #   🧱 Tuples
#Tuples are immutable (cannot be changed).
#Faster and memory-efficient compared to lists.
#Use () instead of [].
my_tuple = ("apple", "banana", "cherry")
print(my_tuple[1])  # banana

#📚 All tuple methods → https://www.w3schools.com/python/python_tuples.asp


#🌿 Sets
#Unordered and do not allow duplicates.
#Use {} instead of [].
my_set = {"apple", "banana", "apple"}
print(my_set)  # Output: {'apple', 'banana'}