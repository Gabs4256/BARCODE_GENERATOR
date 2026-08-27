import random

lista = []

for c in range(12):
    x = random.randint(0,9)
    lista.append(x)

numero_string = ''.join(map(str, lista))

print(numero_string)