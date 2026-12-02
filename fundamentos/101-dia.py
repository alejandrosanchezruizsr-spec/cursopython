
dia = input("Ingresa un día de la semana: ").strip().lower()

if dia == "sábado" or dia == "sabado" or dia == "domingo":
    print("Es fin de semana.")
else:
    print("No es fin de semana.")