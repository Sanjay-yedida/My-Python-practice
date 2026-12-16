# These 4 codes are some methods to check for palindromes.
# A palindrome is a word, phrase, number, or other sequence of characters that reads the same forward and backward.

# Method 1: Using string slicing
'''
string = input("Enter a string: ")
if string.lower() == string[::-1].lower():
    print(f"{string} is a palindrome.")
else:
    print(f"{string} is not a palindrome.") 
'''    

# Method 2: Using a for loop
'''
string = input("Enter a string: ")
is_palindrome = True
for i in range(len(string) // 2):
    if string[i].lower() != string[len(string) - i - 1].lower():
        is_palindrome = False
        break
if is_palindrome:
    print(f"{string} is a palindrome.")
else:
    print(f"{string} is not a palindrome.")
'''

# Method 3: Using the reversed() function
'''
string = input("Enter a string: ")
if string.lower() == ''.join(reversed(string)).lower():
    print(f"{string} is a palindrome.")
else:
    print(f"{string} is not a palindrome.")    
'''    

# Method 4: Using a while loop
string = input("Enter a string: ")
left_index = 0
right_index = len(string) - 1
while left_index < right_index:
    if string[left_index].lower() != string[right_index].lower():
        print(f"{string} is not a palindrome.")
        break
    left_index += 1
    right_index -= 1
else:
    print(f"{string} is a palindrome.")