print("===================================")
print(" PASSWORD STRENGTH CHECKER ")
print("===================================")
password = input("\nEnter your password: ")
length = len(password)
has_digit = False
has_upper = False
has_lower = False
has_special = False
special_characters = "!@#$%^&*"
for char in password:
 if char.isdigit():
 has_digit = True
 elif char.isupper():
 has_upper = True
 elif char.islower():
 has_lower = True
 elif char in special_characters:
 has_special = True
print("\nPassword Analysis Result:")
if length < 6:
 print("Weak Password")
elif length >= 6 and has_digit and has_upper and has_lower:
 if has_special:
 print("Strong Password")
 else:
 print("Medium Password")
else:
 print("Weak Password")
print("\nThank you for using Password Strength Checker!")