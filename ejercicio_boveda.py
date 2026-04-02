

energia = 100
tiempo = 12
cerraduras_abiertas = 0
alarma = False
codigo_parcial = ""
forzar_seguidas = 0
bloqueo = False

agente = input("Ingrese el nombre del agente: ")

while not agente.isalpha():
    print("Error. Ingrese sólo letras")
    agente = input("Ingrese el nombre del agente: ")

print(f"Bienvenido agente {agente}")

while energia > 0 and tiempo > 0 and cerraduras_abiertas < 3 and bloqueo == False:
    print("\n--- ESTADO ---")
    print("Energía: ", energia)
    print("Tiempo: ", tiempo)
    print("Cerraduras abiertas: ", cerraduras_abiertas)
    print("Alarma: ", alarma)
    print("Código parcial: ", codigo_parcial)

    print("\n1. Forzar cerradura")
    print("2. Hackear panel")
    print("3. Descansar")

    opcion = input("Elegí una opción: ")
    while not opcion.isdigit() or opcion not in ("1", "2", "3"):
        opcion = input("Error. Elige 1, 2 o 3: ")

    if opcion == "1":
        energia -= 20
        tiempo -= 2
        forzar_seguidas += 1

        if forzar_seguidas == 3:
            alarma = True
            print("\n Forzaste la cerradura 3 veces seguidas.")
            print("La cerradura se trabó y se activó la alarma.")
            print("No se abrió ninguna cerradura")
        else:
            if energia < 40:
                riesgo = input("Riesgo de alarma. Elegí un número del 1 al 3: ")
                while not riesgo.isdigit() or riesgo not in ("1", "2", "3"):
                    riesgo = input("Error. Elegí 1, 2 o 3: ")

                if riesgo == "3":
                    alarma = True
                    print("\nSe activó la alarma.")

            if not alarma:
                if cerraduras_abiertas < 3:
                    cerraduras_abiertas += 1
                    print("\n Abriste una cerradura forzándola")
            else:
                print("\n No pudiste abrir la cerradura por la alarma.")

    elif opcion == "2":
        energia -= 10
        tiempo -= 3
        forzar_seguidas = 0

        print("\nIniciando hackeo...")
        for paso in range(1, 5):
            codigo_parcial += "A"
            print(f"Paso {paso} de 4 | Código parcial: {codigo_parcial}")

        if len(codigo_parcial) >= 8 and cerraduras_abiertas < 3:
            cerraduras_abiertas += 1
            print("\n El hackeo completó una apertura automática de cerradura.")

    elif opcion == "3":
        tiempo -= 1
        forzar_seguidas = 0

        energia += 15
        if energia > 100:
            energia = 100

        if alarma:
            energia -= 10
            print("\n Descansaste con la alarma activada. Perdiste 10 de energía extra")        

        print("\n Descansaste y recuperaste energía.")

if cerraduras_abiertas == 3:
    print("\n ¡¡¡VICTORIA!!! ABRISTE LAS 3 CERRADURAS Y GANASTE.")
elif energia <= 0 or tiempo <= 0:
    print("\n DERROTA: te quedaste sin energía o sin tiempo.")
          


