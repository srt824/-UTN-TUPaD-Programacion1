# Ejercicio 1— “Caja del Kiosco” 

# Objetivo: Simular una compra con validaciones y cálculo de total. 

# Requisitos 
#  1. Pedir nombre del cliente (solo letras, validar con .isalpha() en while). 
#  2. Pedir cantidad de productos a comprar (número entero positivo, validar con 
#     .isdigit() en while). 
#  3. Por cada producto (usar for): 
#   • Pedir precio (entero, validar .isdigit()). 
#   • Pedir si tiene descuento S/N (validar con while, aceptar s o n en 
#     cualquier mayuscula/minuscula). 
#   • Si tiene descuento: aplicar 10% al precio de ese producto. 
#  4. Al final mostrar: 
#   • Total sin descuentos 
#   • Total con descuentos 
#   • Ahorro total 
#   • Promedio por producto (usar float y formatear con :.2f, ejem: 
#       x = 3.14159 
#       print(f"{x:.2f}")) 
# Validaciones obligatorias 
#  • Sin try/except. 
#  • No aceptar vacío en nombre (si queda vacío, es error). 
#  •  Cantidad > 0 (si ingresa 0, volver a pedir). 
# Salida esperada (ejemplo) 
#  Cliente: Ana 
#  Cantidad de productos: 3 
#  Producto 1 - Precio: 100  Descuento (S/N): s 
#  Producto 2 - Precio: 50   Descuento (S/N): n 
#  Producto 3 - Precio: 200  Descuento (S/N): s 
#  Total sin descuentos: $350 
#  Total con descuentos: $320.00 
#  Ahorro: $30.00 
# Promedio por producto: $106.67


nombre = input("Cliente: ")

while not nombre.isalpha() or nombre == "":
    nombre = input("Error. Ingrese un nombre válido (sólo letras): ")

cantidad = input("Cantidad de productos: ")

while not cantidad.isdigit() or int(cantidad) <= 0:
    cantidad = input("Error. Ingrese una cantidad válida mayor a 0: ")

cantidad = int(cantidad)

total_sin_descuentos = 0
total_con_descuentos = 0

for i in range(1, cantidad + 1):
    precio = input(f"Producto {i} - Precio: ")
    while not precio.isdigit():
        precio = input(f"Error. Ingrese un precio válido para el producto {i}: ")

    precio = int(precio)
    total_sin_descuentos += precio

    descuento = input(f"Producto {i} - Descuento (S/N): ").lower()
    while descuento != "s" and descuento != "n":
        descuento = input(f"Error. Ingresá S o N para el producto {i}: ").lower()

    if descuento == "s":
        precio_con_descuento = precio * 0.90
    else:
        precio_con_descuento = precio

    total_con_descuentos += precio_con_descuento

ahorro_total = total_sin_descuentos - total_con_descuentos
promedio = total_con_descuentos / cantidad

print("\n--- RESUMEN DE COMPRA ---")
print(f"Cliente: {nombre}")
print(f"Cantidad de productos: {cantidad}")
print(f"Total sin descuentos: ${total_sin_descuentos}")
print(f"Total con descuentos: ${total_con_descuentos:.2f}")
print(f"Ahorro: ${ahorro_total:.2f}")
print(f"Promedio por producto: ${promedio:.2f}")

 