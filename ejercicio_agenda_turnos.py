# Ejercicio 3 (Alta) — “Agenda de Turnos con nombres (sin listas)”
# Contexto
# Hay 2 días de atención: Lunes y Martes.
# Cada día tiene cupos fijos:
#  • Lunes: 4 turnos
#  • Martes: 3 turnos
# Reglas
#  1. Pedir nombre del operador (solo letras).
#  2. Menú repetitivo hasta salir:
#    1. Reservar turno
#    2. Cancelar turno (por nombre)
#    3. Ver agenda del día
#    4. Ver resumen general
#    5. Cerrar sistema
#  3. Reservar:
#    . Elegir día (1=Lunes, 2=Martes).
#    . Pedir nombre del paciente (solo letras).
#    . Verificar que no esté repetido en ese día (comparando con las variables ya cargadas).
#    . Guardar en el primer espacio libre (ej. lunes1, lunes2…).
# 4. Cancelar:
#    . Elegir día.
#    . Pedir nombre del paciente (solo letras).
#    . Si existe, cancelar y dejar el espacio vacío ("").
# 5. Ver agenda del día:
#    . Mostrar los turnos del día en orden (Turno 1..N), indicando “(libre)” si está vacío.
# 6. Resumen general:
#    . Turnos ocupados y disponibles por día.
#    . Día con más turnos (o empate).
# Restricciones
# • ❌ No listas, no diccionarios, no sets, no tuplas.
# • ✅ Se permite usar "" como “vacío”.
# • ✅ Validaciones con .isalpha() y .isdigit() (sin try/except).

operador = input("Nombre del operador: ")

while not operador.isalpha():
    print("Error. Ingrese sólo letras.")
    operador = input("Error. Ingrese un nombre válido: ")

lunes1 = ""
lunes2 = ""
lunes3 = ""
lunes4 = ""

martes1 = ""
martes2 = ""
martes3 = ""

opcion = ""

while opcion != "5":
    print("\n--- MENÚ ---")
    print("1. Reservar turno")
    print("2. Cancelar turno")
    print("3. Ver agenda del día")
    print("4. Ver resumen general")
    print("5. Cerrar sistema")

    opcion = input("Opción: ")

    while not opcion.isdigit() or int(opcion) < 1 or int(opcion) > 5:
        opcion = input("Error. Ingrese una opción válida (1 a 5): ")

    if opcion == "1":
        dia = input("Elegir día (1 = Lunes, 2 = Martes): ")
        while not dia.isdigit() or (dia != "1" and dia != "2"):
            dia = input("Error. Elegí 1 para Lunes o 2 para Martes: ")

        paciente = input("Nombre del paciente: ")

        while not paciente.isalpha():
            paciente = input("Error. Ingresá un nombre válido: ")

        if dia == "1":
            if (
                paciente == lunes1
                or paciente == lunes2
                or paciente == lunes3
                or paciente == lunes4
            ):
                print("Error. El paciente ya tiene turno el Lunes.")
            else:
                if lunes1 == "":
                    lunes1 = paciente
                    print("Turno reservado el Lunes - Turno 1")
                elif lunes2 == "":
                    lunes2 = paciente
                    print("Turno reservado el Lunes - Turno 2")
                elif lunes3 == "":
                    lunes3 = paciente
                    print("Turno reservado el Lunes - Turno 3")
                elif lunes4 == "":
                    lunes4 = paciente
                    print("Turno reservado el Lunes - Turno 4")
                else:
                    print("No hay turnos disponibles el Lunes.")
        elif dia == "2":
            if paciente == martes1 or paciente == martes2 or paciente == martes3:
                print("Error. El paciente ya tiene turno el Martes")
            else:
                if martes1 == "":
                    martes1 = paciente
                    print("Turno reservado el Martes - Turno 1")
                elif martes2 == "":
                    martes2 = paciente
                    print("Turno reservado el Martes - Turno 2")
                elif martes3 == "":
                    martes3 = paciente
                    print("Turno reservado el Martes - Turno 3")
                else:
                    print("No hay turnos disponibles el Martes")
    elif opcion == "2":
        dia = input("Elegir día (1 = Lunes, 2 = Martes): ")
        while not dia.isdigit() or (dia != "1" and dia != "2"):
            dia = input("Error. Elegí 1 para Lunes o 2 para Martes: ")

        paciente = input("Nombre del paciente a cancelar: ")
        while not paciente.isalpha():
            paciente = input("Error. Ingrese un nombre válido: ")

        if dia == "1":
            if lunes1 == paciente:
                lunes1 = ""
                print("Turno cancelado.")
            elif lunes2 == paciente:
                lunes2 = ""
                print("Turno cancelado.")
            elif lunes3 == paciente:
                lunes3 = ""
                print("Turno cancelado.")
            elif lunes4 == paciente:
                lunes4 = ""
                print("Turno cancelado.")
            else:
                print("El paciente no tiene turno el Lunes.")

        elif dia == "2":
            if martes1 == paciente:
                martes1 = ""
                print("Turno cancelado")
            elif martes2 == paciente:
                martes2 = ""
                print("Turno cancelado")
            elif martes3 == paciente:
                martes3 = ""
                print("Turno cancelado")
            else:
                print("El paciente no tiene turno el Martes.")

    elif opcion == "3":
        dia = input("Elegir dia (1 = Lunes, 2 = Martes): ")
        while not dia.isdigit() or (dia != "1" and dia != "2"):
            dia = input("Error. Elegí 1 para Lunes o 2 para Martes: ")

        if dia == "1":
            print("\nAgenda de Lunes: ")
            
            if lunes1 == "":
                print("Turno 1: (libre)")
            else:
                print("Turno 1: ", lunes1)
            
            if lunes1 == "":
                print("Turno 2: (libre)")
            else:
                print("Turno 2: ", lunes2)

            if lunes1 == "":
                print("Turno 3: (libre)")
            else:
                print("Turno 3: ", lunes3)

            if lunes1 == "":
                print("Turno 4: (libre)")
            else:
                print("Turno 4: ", lunes4)
        
        elif dia == "2":
            print("\nAgenda de Martes: ")

            if martes1 == "":
                print("Turno1: (libre)")
            else:
                print("Turno 1: ", martes1)

            if martes2 == "":
                print("Turno 2: (libre)")
            else:
                print("Turno 2 ", martes2)

            if martes3 == "":
                print("Turno 3: (libre)")
            else:
                print("Turno 3 ", martes2)

    elif opcion == "4":
        ocupados_lunes = 0
        ocupados_martes = 0

        if lunes1 != "":
            ocupados_lunes +=1
        
        if lunes2 != "":
            ocupados_lunes +=1

        if lunes3 != "":
            ocupados_lunes +=1
        
        if lunes4 != "":
            ocupados_lunes +=1


        if martes1 != "":
            ocupados_martes += 1
        
        if martes2 != "":
            ocupados_martes += 1

        if martes3 != "":
            ocupados_martes += 1

        disponibles_lunes = 4 - ocupados_lunes
        disponibles_martes = 3 - ocupados_martes

        print("\n--- RESUMEN GENERAL ---")
        print(f"Lunes: ocupados {ocupados_lunes} - disponibles {disponibles_lunes}")
        print(f"Martes: ocupados {ocupados_martes} - disponibles {disponibles_martes}")

        if ocupados_lunes > ocupados_martes:
            print("Día con más turnos: Lunes")
        elif ocupados_martes > ocupados_lunes:
            print("Día con más turnos: Martes")
        else:
            print("Día con más turnos: Empate")

    elif opcion == "5":
        print("Sistema cerrado.")
        
