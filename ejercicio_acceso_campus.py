# Ejercicio 2  — “Acceso al Campus y Menú Seguro” 
# Objetivo: Login con intentos + menú de acciones con validación estricta. 
# Requisitos 
# 1. Definir credenciales fijas en el código: 
#   • usuario correcto: "alumno" 
#   • clave correcta: "python123" 
# 2. Permitir máximo 3 intentos para ingresar usuario y clave. 
# 3. Si falla 3 veces: mostrar “Cuenta bloqueada” y terminar. 
# 4. Si ingresa bien: mostrar un menú repetitivo (usar while) hasta elegir salir: 
#   1. Ver estado de inscripción (mostrar “Inscripto”) 
#   2. Cambiar clave (pedir nueva clave y confirmación; deben 
#      coincidir) 
#   3. Mostrar mensaje motivacional (1 frase) 
#   4. Salir 
# 5. Validación del menú: 
#   • Debe ser número (.isdigit()) 
#   • Debe estar entre 1 y 4 
#   Cambio de clave 
#   • La nueva clave debe tener mínimo 6 caracteres (validar con len()), si no, 
#     rechazar. 
# Salida esperada  
# Intento 1/3 - Usuario: alumno 
# Clave: xxx 
# Error: credenciales inválidas. 
# Intento 2/3 - Usuario: alumno 
# Clave: python123 
# Acceso concedido. 
# 1) Estado  2) Cambiar clave  3) Mensaje  4) Salir 
# Opción: a 
# Error: ingrese un número válido. 
# Opción: 5 
# Error: opción fuera de rango. 
# Opción: 2 
# Nueva clave: 123 
# Error: mínimo 6 caracteres.


usuario_correcto = "alumno"
clave_correcta = "python123"

intentos = 0
acceso = False

while intentos < 3:
    print(f"Intento {intentos + 1}/3")
    usuario = input("Usuario: ")
    clave = input("Clave: ")

    if usuario == usuario_correcto and clave == clave_correcta:
        print("Acceso concedido.")
        acceso = True
        break
    else:
        print("Error: credenciales inválidas")
        intentos += 1

if not acceso:
    print("Cuenta bloqueada")
else:
    opcion = ""

    while opcion != "4":
        print("\n1) Estado  2) Cambiar clave    3) Mensaje  4) Salir")
        opcion = input("opción: ")

        while not opcion.isdigit():
            opcion = input("Error: ingrese un número válido. Opción: ")

        while int(opcion) < 1 or int(opcion) > 4:
            opcion = input("Error: opción fuera de rango. Opción: ")

            while not opcion.isdigit():
                opcion = input("Error: ingrese un número válido. Opción: ")

        if opcion == "1":
            print("Inscripto")
        elif opcion == "2":
            nueva_clave = input("Nueva clave: ")

            while len(nueva_clave) < 6:
                nueva_clave = input("Error: mínimo 6 caracteres. Nueva clave: ")

            confirmar = input("Confirmar clave: ")

            while nueva_clave != confirmar:
                print("Error: las claves no coinciden.")
                nueva_clave = input("Nueva clave: ")

                while len(nueva_clave) < 6:
                    nueva_clave = input("Error: mínimo 6 caracteres. Nueva clave: ")

                confirmar = input("Confirmar clave: ")

            clave_correcta = nueva_clave
            print("La Clave ha sido cambiada correctamente")

        elif opcion == "3":
            print("La clave es nunca abandonar.")
        elif opcion == "4":
            print("Saliste del sistema.")    
                
