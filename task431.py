
numbers = list(map(int, input("Введіть список чисел ").split()))


n = int(input("Введіть число n "))


for num in numbers:
    if num == n or num == 0:  
        break
    if num % 2 == 0:          
        print(num)
