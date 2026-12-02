def descifrar_cesar(mensaje):
    resultado = ""

    for letra in mensaje:
        if letra.isalpha():
            base = ord('A') if letra.isupper() else ord('a')
            nueva_letra = chr((ord(letra) - base - 3) % 26 + base)
            resultado += nueva_letra
        else:
            resultado += letra

    return resultado


mensaje = input("Escribe el mensaje cifrado: ")
print("Mensaje descifrado:", descifrar_cesar(mensaje))