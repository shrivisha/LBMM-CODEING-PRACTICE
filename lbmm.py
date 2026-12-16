n = int(input("Enter number of elements: "))
numbers = []
for i in range(n):
    num = int(input())
    numbers.append(num)
numbers.sort()
print(numbers)
