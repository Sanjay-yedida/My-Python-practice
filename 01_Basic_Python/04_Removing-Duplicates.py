#REMOVING DUPLICATE ELEMENTS WHILE PRESERVING THE ORDER OF THE LIST
n = int(input("Enter the number of elements in the list: "))
l = []

for i in range(n):
    element = input(f"Enter element {i+1}: ")
    l.append(element)

unique_list = []
for item in l:
    if item not in unique_list:
        unique_list.append(item)

print("List after removing duplicates:", unique_list)