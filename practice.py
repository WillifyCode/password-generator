import random, string

length = int(input("How many characters would you like your password to be?"))

if length < 4:
    print("Your password must be at least 4 characters to meet your requirement!")
else:
    # Defining the variables
    lowercase = string.ascii_lowercase
    upppercase = string.ascii_uppercase
    numbers = string.digits
    symbols = string.punctuation

# Contatenating the variables
all_char = lowercase + upppercase + numbers + symbols

sample = random.sample(all_char, length)

# join the result
final_password = "".join(sample)
print("Your genrated password is: ", final_password)