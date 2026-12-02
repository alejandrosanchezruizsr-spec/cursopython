
vidas = int(input("Ingrese las vidas del jugador: "))
puntaje = int(input("Ingrese su puntaje: "))
tiene_llave = input("¿Tiene la llave? (s/n): ").strip().lower()

if vidas <= 0:
    print("GAME OVER")
elif puntaje >= 1000 and tiene_llave == 's':
    print("¡GANASTE!")
elif puntaje >= 1000 and tiene_llave != 's':
    print("Busca la llave para abrir la puerta")
else:
    print("Sigue jugando")