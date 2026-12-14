string = input("Enter a string: ")
v=0
c=0
vowels = ['a','e','i','o','u']
for i in string:
    if i.lower() in vowels:
        v+=1
    else:
        c+=1 
print(f"Number of Vowels = {v}\nNumber of consonants = {c}")           