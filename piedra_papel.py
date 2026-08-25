import random

movimientos = ["piedra","papel","tijera"]

puntos_usuario = 0
puntos_ia = 0


while puntos_usuario < 3 and puntos_ia < 3:

    movimiento_ia = random.choice(movimientos)
    movimiento_usuario = input("Introduce tu movimiento (PIEDRA\PAPEL\TIJERA): ")


    if movimiento_usuario.lower() not in movimientos:
        print("El movimiento no esta permitido")
        #quit()

    print(F"Has sacado {movimiento_usuario}")
    print(F"El ordenador ha sacado {movimiento_ia}")


    if movimiento_usuario.lower() == "piedra":
        if movimiento_ia == "piedra":
            print("Has empatado")
        elif movimiento_ia == "papel":
            print("Has perdido")
            puntos_ia += 1
        elif movimiento_ia == "tijera":
            print("Has ganado")
            puntos_usuario += 1
    elif movimiento_usuario.lower() == "papel":
        if movimiento_ia == "piedra":
            print("Has ganado")
            puntos_usuario += 1
        elif movimiento_ia == "papel":
            print("Has empatado")
        elif movimiento_ia == "tijera":
            print("Has perdido")
            puntos_ia += 1
    elif movimiento_usuario.lower() == "tijera":
        if movimiento_ia == "piedra":
            print("Has perdido")
            puntos_ia += 1
        elif movimiento_ia == "papel":
            print("Has ganado")
            puntos_usuario += 1
        elif movimiento_ia == "tijera":
            print("Has empatado")

    print(f"MARCADOR: {puntos_usuario} - {puntos_ia}")



if puntos_usuario > puntos_ia:
    print(f"Enhorabuena, has ganado! Resultado: {puntos_usuario} - {puntos_ia}")
else:
    print(f"Has perdido. Resultado: {puntos_usuario} - {puntos_ia}")