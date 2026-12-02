import random
import os

vida = 100
boss = 300
pociones = 3
jugador = [7, 3]
enemigo = [0, 3]

while vida > 0 and boss > 0:
    os.system("cls" if os.name == "nt" else "clear")

    # DIBUJAR TABLERO
    for f in range(8):
        for c in range(8):
            if [f, c] == jugador:
                print("🧑", end="")
            elif [f, c] == enemigo:
                print("👹", end="")
            else:
                print("🟩", end="")
        print()

    print(f"\n❤️ Vida: {vida} | 👹 Boss: {boss}")
    print(f"🧪 Pociones: {pociones}")
    print("\n1. ⚔️ Pelear\n2. ❤️ Curar\n3. 🏃 Moverse")

    op = input("\nElige: ")

    if op == "1":
        daño = random.randint(20, 40)
        boss = max(0, boss - daño)
        print(f"¡Hiciste {daño} de daño!")

    elif op == "2":
        if pociones > 0:
            vida = min(100, vida + 30)
            pociones -= 1
            print("🧪 ¡Te curaste +30 de vida!")
        else:
            print("❌ ¡No te quedan pociones!")
            input("\nPresiona ENTER para continuar...")
            continue

    elif op == "3":
        d = input("W/A/S/D: ").lower()
        if d == "w": jugador[0] -= 1
        if d == "s": jugador[0] += 1
        if d == "a": jugador[1] -= 1
        if d == "d": jugador[1] += 1

        jugador[0] = max(0, min(7, jugador[0]))
        jugador[1] = max(0, min(7, jugador[1]))

    else:
        print("Opción inválida.")
        input("\nPresiona ENTER para continuar...")
        continue

    if boss <= 0:
        break

    # ATAQUE ALEATORIO DEL BOSS (28 casillas para mayor presión)
    ataques = [
        [random.randint(0, 7), random.randint(0, 7)]
        for _ in range(28)
    ]

    print("\n👹 ¡EL BOSS ATACA!")
    for f in range(8):
        for c in range(8):
            if [f, c] == jugador:
                print("🧑", end="")
            elif [f, c] == enemigo:
                print("👹", end="")
            elif [f, c] in ataques:
                print("💥", end="")
            else:
                print("🟩", end="")
        print()

    veces_golpeado = ataques.count(jugador)
    if veces_golpeado > 0:
        daño_total = sum(random.randint(20, 35) for _ in range(veces_golpeado))
        vida = max(0, vida - daño_total)
        print(f"💥 ¡Recibiste {daño_total} de daño! (Golpes: {veces_golpeado})")
    else:
        print("💨 ¡Esquivaste por poco!")

    input("\nPresiona ENTER para continuar...")

print("\n🏆 ¡GANASTE!" if boss <= 0 else "\n💀 GAME OVER")