import random

# Opciones válidas
opciones = ["Piedra", "Papel", "Tijera"]

# Solicitar elección del jugador
eleccion = input("Elige una opción (Piedra, Papel, Tijera): ").capitalize()

# Validar entrada
if eleccion not in opciones:
    print("Opción no válida. Debes elegir Piedra, Papel o Tijera.")
else:
    print(f"Elegiste: {eleccion}")

    # Elección de la CPU
    cpu = random.choice(opciones)
    print(f"La CPU eligió: {cpu}")

    # Determinar resultado
    if eleccion == cpu:
        print("Empate")
    elif (
        (eleccion == "Piedra" and cpu == "Tijera") or
        (eleccion == "Papel" and cpu == "Piedra") or
        (eleccion == "Tijera" and cpu == "Papel")
    ):
        print("¡Ganaste!")
    else:
        print("Perdiste")



