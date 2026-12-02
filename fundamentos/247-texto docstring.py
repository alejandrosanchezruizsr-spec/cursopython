
def contar_vocales(texto):
    """
    Cuenta cuántas vocales contiene un texto.
    """
    vocales = "aeiouáéíóúAEIOUÁÉÍÓÚ"
    contador = 0

    for letra in texto:
        if letra in vocales:
            contador += 1

    return contador


def invertir(texto):
    """
    Invierte el orden de los caracteres de un texto.
    """
    return texto[::-1]


# Ejemplos
print(contar_vocales("Hola mundo"))
print(invertir("Hola mundo"))


# Revisar la documentación
help(contar_vocales)
help(invertir)
