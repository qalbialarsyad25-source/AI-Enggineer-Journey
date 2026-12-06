counter = 1
total = 0

for i in range(1, 11):
    print(i)

print()

while counter <= 5:
    print(counter)
    counter += 1

print()

for i in range(1, 11):
    total += i

print(f"Total: {total}")