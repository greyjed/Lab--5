numbers = list(map(int, input("Введіть список чисел:").split()))

mn = min(numbers)
mx = max(numbers)

for i in range(len(numbers)):
    if numbers[i] == mn:
        numbers[i] = mx
    elif numbers[i] == mx:
        numbers[i] = mn

print(numbers)
