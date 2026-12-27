for i in range(1, 4):
    print(i)          # 1, 2, 3 on separate lines

count = 3
while count > 0:
    print(count)
    count -= 1        # without this, the loop never ends

total = 0                       # running sum
for n in range(1, 11):
    if n == 3:
        continue                # skip 3
    if n == 6:
        break                   # stop before adding 6
    total += n
print(total)                    # 1 + 2 + 4 + 5 = 12