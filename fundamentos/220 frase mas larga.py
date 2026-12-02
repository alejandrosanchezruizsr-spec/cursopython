
frase = input("Ingrese una frase: ")

frase = frase.replace(",", "")

palabras = frase.split()
mas_larga = ""

for palabra in palabras:
    if len(palabra) > len(mas_larga):
        mas_larga = palabra

if mas_larga == "":
    print("No ingresó ninguna palabra")
else:
    print("La palabra más larga es:", mas_larga)
    print("Tiene", len(mas_larga), "letras")
