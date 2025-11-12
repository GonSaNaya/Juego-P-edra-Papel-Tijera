nombre1 = input("¿Cómo se llamará el jugador 1?: ").upper()
nombre2 = input("¿Cómo se llamará el jugador 2?: ").upper()

puntos_j1 = 0
puntos_j2 = 0
puntos_a_conseguir = 3

while puntos_j1 < puntos_a_conseguir and puntos_j2 < puntos_a_conseguir:
    jugador1 = input(f"Hola {nombre1} ¿Qué eliges? Piedra, papel o tijera?: ").lower()
    jugador2 = input(f"Hola {nombre2} ¿Qué eliges? Piedra, papel o tijera?: ").lower()

    condicion1 = jugador1 == "piedra" and jugador2 == "tijera"
    condicion2 = jugador1 == "papel" and jugador2 == "piedra"
    condicion3 = jugador1 == "tijera" and jugador2 == "papel"

    if  jugador1 == jugador2:
        print("Ha sido un empate!!")

    elif condicion1 or condicion2 or condicion3:
        puntos_j1 += 1
        print(f"Ha ganado: {nombre1} lleva {puntos_j1} punto/s y {nombre2} lleva {puntos_j2} puntos.")
    else:
        puntos_j2 += 1
        print(f"Ha ganado: {nombre2} lleva {puntos_j2} punto/s y {nombre1} lleva {puntos_j1} puntos.")

#Mostrar ganador final
if puntos_j1 == puntos_a_conseguir:
    print(f"Ganó la partida {nombre1} con {puntos_j1} puntos sobre {puntos_j2} que consiguio {nombre2}")
else:
    print(f"Ganó la partida {nombre2} con {puntos_j2} puntos sobre {puntos_j1} que consiguio {nombre1}")