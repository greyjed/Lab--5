shift = int(input("Введіть розмір зсуву шифрування"))
text = input("Введіть текст")

start = 0x1F600      
end = 0x1F64F        
a_size = end - start + 1

result = ""

for ch in text:
    code = ord(ch) #перетворює символ в його числовий код
    if start <= code <= end:
        n_code = start + ((code - start + shift) % a_size)
        result += chr(n_code) #перетворює числовий код назад в символ
    else:
        result += ch  
print(result)
