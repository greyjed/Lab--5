a = list(map(int, input("Введіть список чисел ").split()))

p = 0  # позиція, куди ставимо наступний ненульовий елемент

for i in range(len(a)):
    if a[i] != 0:
        a[p], a[i] = a[i], a[p]   
        p += 1

print(a)
