#Read a full name and print the initials, for example keerthana guiry → K.G.
name = input("Enter full name: ")
initials = ""

for part in name.split():
    initials += part[0].upper() + "."
print(initials)