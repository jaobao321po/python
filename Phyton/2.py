x = input("Digite uma string: ")

y = 0
z = 0

for char in x:
    y += 1
    if char == 'a' or char == 'A':
        z += 1

print("Letras:",y)
print("letras a:",z) 