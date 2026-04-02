print("--- BIENVENIDO A LA ARENA ---")

nombre = input("Nombre del Gladiador: ")
while not nombre.isalpha():
    print("Error: sólo se permiten letras.")
    nombre = input("Nombre del Gladiador: ")

vida_jugador = 100
vida_enemigo = 100
pociones = 3
danio_pesado = 15
danio_enemigo = 12
turno_gladiador = True
juego_activo = True

print("=== INICIO DEL COMBATE ===")

while vida_jugador > 0 and vida_enemigo > 0 and juego_activo:
    if turno_gladiador:
        print("\n" + nombre + "(HP: " + str(vida_jugador) + ") vs Enemigo (HP: " + str(vida_enemigo) + ") |  pociones: " + str(pociones))
        print("Elige acción: ")
        print("1. Ataque Pesado")
        print("2. Ráfaga Veloz")
        print("3. Curar")

        opcion = input("Opción: ")

        while not opcion.isdigit():
            print("Error: Ingrese un número válido.")
            opcion = input("Opción: ")

        while opcion != "1" and opcion != "2" and opcion != "3":
            print("Error: la opción debe ser 1, 2 o 3.")
            opcion = input("Opción: ")
            while not opcion.isdigit():
                print("Error: Ingrese un número válido.")
                opcion = input("Opción: ")
                
        if opcion == "1":
            danio_final = danio_pesado

            if vida_enemigo < 20:
                danio_final = danio_pesado * 1.5
                print("¡Golpe Crítico!")

            vida_enemigo -= danio_final 
            print(f"¡Atacaste al enemigo por {danio_final} puntos de daño!")

        elif opcion == "2":
            print("¡Inicias una ráfaga de golpes!")
            for i in range(3):
                vida_enemigo -= 5
                print("Golpe conectado por 5 de daño")

        elif opcion == "3":
            if pociones > 0:
                vida_jugador += 30
                if vida_jugador > 100:
                    vida_jugador = 100
                pociones -= 1
                print("Usaste una poción y recuperaste 30 HP.")
            else:
                print("¡No quedan pociones!")

        if vida_enemigo > 0:
            vida_jugador -= danio_enemigo
            print("¡El enemigo contraataca por 12 puntos!")
        else:
            juego_activo = False

        turno_gladiador = False

    else:
        turno_gladiador = True
        if vida_jugador > 0 and vida_enemigo > 0:
            print("=== NUEVO TURNO ===")

if vida_jugador > 0:
    print(f"\n¡VICTORIA! {nombre} ha ganado la batalla.")
else:
    print("\nDERROTA. Has caído en combate.")
