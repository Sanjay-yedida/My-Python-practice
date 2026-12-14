string = input("Enter a string: ")
v=0
c=0
for i in string:
    if i.isalpha() and i.lower() in 'aeiou':
        v+=1
    elif i.isalpha():
        c+=1
print(f"Number of Vowels = {v}\nNumber of consonants = {c}")