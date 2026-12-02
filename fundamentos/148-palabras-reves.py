palabra = input("Ingresa una palabra: ")

for letra in palabra[::-1]:
    print(letra, end="")

print()