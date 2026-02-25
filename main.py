from random import randint
numbers = []

for i in range(5) :
    num = randint(1,40)
    numbers.append(num)

print(numbers)
print(max(numbers))
print(sum(numbers)/len(numbers))

