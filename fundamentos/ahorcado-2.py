dibujos = [
    """
  +---+
  |   |
      |
      |
      |
      |
=========""",
    """
  +---+
  |   |
  O   |
      |
      |
      |
=========""",
    """
  +---+
  |   |
  O   |
  |   |
      |
      |
=========""",
    """
  +---+
  |   |
  O   |
 /|   |
      |
      |
=========""",
    """
  +---+
  |   |
  O   |
 /|\\  |
      |
      |
=========""",
    """
  +---+
  |   |
  O   |
 /|\\  |
 /    |
      |
=========""",
    """
  +---+
  |   |
  O   |
 /|\\  |
 / \\  |
      |
=========""",
]

palabra = "quetzal"
adivinadas = []
falladas = []
errores = 0
max_errores = 6

while errores < max_errores:
    print(dibujos[errores])
    progreso = [l if l in adivinadas else "_" for l in palabra]
    print("Palabra:", " ".join(progreso))
    print("Letras falladas:", " ".join(sorted(falladas)))

    if "_" not in progreso:
        print(f"\n¡Ganaste! La palabra secreta era '{palabra}'")
        break

    letra = input("\nIngrese una letra: ").lower().strip()

    # Validar que sea una sola letra válida
    if len(letra) != 1 or not letra.isalpha():
        print("Por favor, ingresa solo una letra válida.")
        continue

    # Avisar si repite letra sin contarla como error
    if letra in adivinadas or letra in falladas:
        print(f"Ya habías ingresado la letra '{letra}'. Intenta con otra.")
        continue

    if letra in palabra:
        adivinadas.append(letra)
        print(f"¡Bien! La letra '{letra}' está en la palabra")
    else:
        falladas.append(letra)
        errores += 1
        print(f"La letra '{letra}' no está. Errores {errores}/{max_errores}")
else:
    print(dibujos[errores])
    print(f"\nPerdiste. La palabra secreta era '{palabra}'")