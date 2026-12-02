
def km_a_millas(km):
    return km * 0.621371

def celsius_a_fahrenheit(c):
    return (c * 9/5) + 32

def libras_a_kg(libras):
    return libras * 0.453592

conversiones = {
    "1": km_a_millas,
    "2": celsius_a_fahrenheit,
    "3": libras_a_kg
}

print("=== CONVERSOR DE UNIDADES ===")
print("1. Kilómetros a millas")
print("2. Celsius a Fahrenheit")
print("3. Libras a kilogramos")

opcion = input("Elige una opción: ")

if opcion in conversiones:
    cantidad = float(input("Ingresa la cantidad a convertir: "))
    resultado = conversiones[opcion](cantidad)
    print("El resultado es:", resultado)
else:
    print("Opción no válida")
