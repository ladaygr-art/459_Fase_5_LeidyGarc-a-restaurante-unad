# Leidy Dayana García Pinzón
# Grupo: 213022_459
# Programa: Ingeniería Multimedia
# Código Fuente: autoría propia

print("Bienvenido al Menú del Restaurante")
Menu = [
    ["Arepa con huevo", "Desayunos", 5000 ],
    ["Caldo de papa", "Desayunos", 10000 ],
    ["Pechuga a la plancha", "Almuerzos", 15000 ],
    ["Pasta con carne", "Almuerzos", 15000 ],
    ["Combo de bandeja paisa y jugo natural", "Almuerzos", 25000 ],
    ["Combo de lechona, ensalada y jugo natural", "Almuerzos", 30000 ],
    ["Limonada", "Bebidas", 5000 ],
    ["Jugo Natural", "Bebidas", 8000 ],
    ["Malteada", "Bebidas", 10000 ],
]

categoria_objetivo = "Almuerzos"
umbral = 20000
descuento = 0.15

def calcular_precio_final(producto):
    
    categoria = producto[1]
    precio = producto[2]
    
    if categoria == categoria_objetivo and precio > umbral:
        dinero_descuento = precio * descuento
        precio_final = precio - dinero_descuento
    else:
        dinero_descuento = 0
        precio_final = precio
        
    return precio_final, dinero_descuento

print(" ────୨ৎ────  Menú del Restaurante  ────୨ৎ──── ")
for i in range(len(Menu)):
        print(i + 1, "-", Menu[i][0], "|", Menu[i][1], "| Precio: $", Menu[i][2])
print("")
print("    Realizar Pedido    ")

continuar = "Si"
total_pedido = 0
total_descuento = 0
pedido = []
while continuar in ["si", "Si", "SI"]:
    try:
        opcion = int(input("Ingrese el número del producto que desea pedir: "))
        
        if opcion >= 1 and opcion <= len(Menu):
            producto_elegido = Menu[opcion - 1]
            pedido.append(producto_elegido) 
            total_pedido = total_pedido + producto_elegido[2]
            print("Producto agregado correctamente.")

        else:
            print("")
            print("Opción inválida. Por favor, seleccione un número válido del menú.")
            print("")
    except ValueError:
        print("")
        print("Entrada inválida. Por favor, ingrese sólamente números.")
        print("")
        continue

    continuar = input("¿Desea agregar otro producto? (si/no): ").strip().lower()
    
    while continuar != "si" and continuar != "no":
        print("")
        print("Respuesta inválida")
        print("")
        continuar = input("¿Desea agregar otro producto? (si/no): ").strip().lower()

print("")
print(" ────୨ৎ────  Detalle del Pedido  ────୨ৎ──── ")

for elemento in pedido:
        
    producto_elegido = elemento[0]
    categoria = elemento[1]
    precio = elemento[2]
    
    precio_final, dinero_descuento = calcular_precio_final(elemento)

    total_descuento = total_descuento + dinero_descuento
    
    print("Producto:", producto_elegido, "categoria:", categoria)
    print("Precio base: $", precio)
    print("Descuento: $", dinero_descuento)
    print("Precio final: $", precio_final)

total_final = total_pedido - total_descuento

            
print("")
print(" ────୨ৎ────  RESUMEN DEL PEDIDO  ────୨ৎ──── ")
print("")
print("Subtotal: $", total_pedido)
print("")
print("Dinero descontado: $", total_descuento)
print("Total a pagar: $", total_final)
print("")
print("¡Gracias por su compra!")