#Build a Password Checker. A valid password has at least 8 characters, no spaces, at least one digit and at least one uppercase letter. Print every rule that fails. Hint: loop through the characters and look up isupper().
password = input("Enter password: ")

has_digit = False
has_upper = False
valid=True
# check each of the four rules here
if len(password)<8:
    print("too short!")
    valid=False
if " " in password:
    print("Password must not contain spaces")
    valid=False
for ch in password:
    if ch.isdigit():
        has_digit = True
    if ch.isupper():
        has_upper = True
if not has_digit:
    print("Needs at least one digit")
    valid = False
if not has_upper:
    print("Needs at least one uppercase letter")
    valid = False
if valid:
    print("Strong password")
