import string
import random
special_key=''.join(random.choice(string.ascii_lowercase+ string.digits)for _ in range(4))
print('welcome to password_genarator.com!')
print("you will get your new password, after you enter the special keyword.")
print("this is a mandatory verification.")

user=(input("enter 'key' to know your special keyword: "))

if user == 'key':
    key=input(f"your special keyword is '{special_key}', please enter that: ")
else:
    print("INVALID KEYWORD")
    key=None

letters=string.ascii_letters
digits=string.digits
symbols=string.punctuation
all_chars= letters + digits + symbols
if key == special_key:
    while True:
      try:
       length=int(input("enter desired password length (9 digit max): "))
       break
      except ValueError:
         print("invalid input! please enter a number.")
    
    print("here is your new password for personal accounts:")
    password = ''.join(random.choice(all_chars) for _ in range(length))
    print(password)