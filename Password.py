import random
letter = ['a','b','c','d','e','f','g','h','i','j','k','l','m','o','p','q','r','s','t','u','v','w','x','y','z','A','B','C','D','E','F','G','H','I','J','K','L','M','N','O','P','Q','R','S','T','U','V','W','X','Y','Z']
number = ['1', '2', '3', '4', '5', '6', '7', '8', '9', '0']
character = ['!', '#', '$', '%', '&', '(', ')', '*', '+','@']
print("Welcome To Password Generator")
nr_letter = int(input("How many letters do you want?\n"))
nr_number = int(input("How many numbers do you want?\n"))
nr_character = int(input("How many characters do you want?\n"))

password = ""

for char in range(1, nr_letter + 1):
    password += random.choice(letter)
for char in range(1, nr_number + 1):
    password += random.choice(number)
for char in range(1, nr_character + 1):
    password += random.choice(character)

#print(password)
shuffled_password = ''.join(random.sample(password, len(password)))
print(shuffled_password)
