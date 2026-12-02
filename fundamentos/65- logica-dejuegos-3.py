
# Un jugador tiene vida = 100 y escudo = 20.
vida = 100
escudo = 20

# El enemigo con ataque de 35 ataca. El escudo recibe 20.
ataque = 35
danio = ataque - escudo
vida = vida - danio
escudo = 0

# Gana 50 puntos multiplicamos por un bonus = 2.
puntos = 50
bonus = 2
puntos = puntos * bonus

# Muestra la vida, el puntaje y la expresión vida <= 0
print("Vida:", vida)
print("Puntaje:", puntos)
print("¿El jugador perdió?", vida <= 0)
