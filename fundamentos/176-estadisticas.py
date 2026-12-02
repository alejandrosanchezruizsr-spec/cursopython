
numeros = []

for i in range(5):
    num = float(input(f"Ingresa el número {i + 1}: "))
    numeros.append(num)

suma = sum(numeros)
promedio = suma / len(numeros)
mayor = max(numeros)
menor = min(numeros)

print("\n--- Resultados ---")
print(f"Lista de números: {numeros}")
print(f"Suma: {suma}")
print(f"Promedio: {promedio}")
print(f"Número mayor: {mayor}")
print(f"Número menor: {menor}")