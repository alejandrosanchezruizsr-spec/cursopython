
def es_par(n):
    return n % 2 == 0

numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

contador = 0

for n in numeros:
    if es_par(n):
        contador += 1

print("Cantidad de números pares:", contador)
