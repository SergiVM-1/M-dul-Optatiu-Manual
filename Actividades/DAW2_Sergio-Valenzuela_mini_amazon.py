catalogo = {
    "A001": {"nombre": "Teclado Mecánico", "precio": 49.99, "stock": 10, "peso_kg": 0.9},
    "A002": {"nombre": "Ratón Gaming", "precio": 25.50, "stock": 5, "peso_kg": 0.2},
    "A003": {"nombre": "Monitor 24\"", "precio": 149.00, "stock": 3, "peso_kg": 3.5},
    "A004": {"nombre": "Auriculares", "precio": 35.99, "stock": 0, "peso_kg": 0.4},
    "A005": {"nombre": "Webcam HD", "precio": 39.90, "stock": 7, "peso_kg": 0.3}
}

codigos_promo = {
    "ENVIOFREE": {"tipo": "envio", "descuento": 1.0},
    "DESC10": {"tipo": "total", "descuento": 0.10}
}

carrito = {}
pedidos_confirmados = []
pedidos_cancelados = []
ventas = {}

#Funciones
def mostrar_catalogo(catalogo):
    print("\n--- CATÁLOGO ---")
    for codigo, datos in catalogo.items():
        print(f"{codigo} - {datos['nombre']} | {datos['precio']}€ | Stock: {datos['stock']}")

def validar_codigo_producto(catalogo, codigo):
    for cod in catalogo:
        if cod == codigo:
            return True
    else:
        return False

def agregar_al_carrito(carrito, catalogo, codigo, cantidad):
    for cod in catalogo:
        if cod == codigo:
            if catalogo[cod]["stock"] >= cantidad:
                carrito[codigo] = carrito.get(codigo, 0) + cantidad
                print("Producto añadido al carrito")
            else:
                print("No hay stock suficiente")
            break
    else:
        print("El producto no existe en el catálogo")

def calcular_totales(carrito, catalogo, iva=0.21):
    subtotal = 0
    peso_total = 0

    for codigo, cantidad in carrito.items():
        subtotal += catalogo[codigo]["precio"] * cantidad
        peso_total += catalogo[codigo]["peso_kg"] * cantidad

    iva_total = subtotal * iva
    total = subtotal + iva_total

    return subtotal, iva_total, total, peso_total

def calcular_envio(peso_total, zona="Peninsula"):
    if peso_total == 0:
        return 0
    if zona == "Peninsula":
        return 5 + peso_total
    else:
        return 10 + peso_total * 2

def aplicar_promos(total, envio, *codigos):
    for codigo in codigos:
        if codigo in codigos_promo:
            promo = codigos_promo[codigo]
            if promo["tipo"] == "envio":
                envio = envio * (1 - promo["descuento"])
            elif promo["tipo"] == "total":
                total = total * (1 - promo["descuento"])
    return total, envio

#Menu while
while True:
    print("\n--- MENÚ ---")
    print("1. Ver catálogo")
    print("2. Añadir producto al carrito")
    print("3. Quitar producto del carrito")
    print("4. Ver carrito")
    print("5. Confirmar pedido")
    print("0. Salir")

    opcion = input("Elige una opción: ")

    if opcion == "1":
        mostrar_catalogo(catalogo)

    elif opcion == "2":
        codigo = input("Código del producto: ").upper()
        if validar_codigo_producto(catalogo, codigo):
            cantidad = int(input("Cantidad: "))
            agregar_al_carrito(carrito, catalogo, codigo, cantidad)
        else:
            print("Código no válido")

    elif opcion == "3":
        codigo = input("Código a quitar: ").upper()
        if codigo in carrito:
            del carrito[codigo]
            print("Producto eliminado")
        else:
            print("El producto no está en el carrito")

    elif opcion == "4":
        print("\n--- CARRITO ---")
        if not carrito:
            print("Carrito vacío")
        for codigo, cantidad in carrito.items():
            print(f"{catalogo[codigo]['nombre']} x {cantidad}")

    elif opcion == "5":
        if not carrito:
            print("El carrito está vacío")
            continue

        subtotal, iva_total, total, peso = calcular_totales(carrito, catalogo)
        envio = calcular_envio(peso)

        codigos = input("Introduce códigos promo (separados por espacio): ").upper().split()
        total, envio = aplicar_promos(total, envio, *codigos)

        print("\n--- RESUMEN ---")
        print(f"Subtotal: {subtotal:.2f}€")
        print(f"IVA: {iva_total:.2f}€")
        print(f"Envío: {envio:.2f}€")
        print(f"TOTAL: {total + envio:.2f}€")

        confirmar = input("¿Confirmar pedido? (s/n): ").lower()

        if confirmar == "s":
            for codigo, cantidad in carrito.items():
                catalogo[codigo]["stock"] -= cantidad
                ventas[codigo] = ventas.get(codigo, 0) + cantidad
            pedidos_confirmados.append(carrito.copy())
            print("Pedido CONFIRMADO")
        else:
            pedidos_cancelados.append(carrito.copy())
            print("Pedido CANCELADO")

        carrito.clear()

    elif opcion == "0":
        print("Saliendo del programa")
        break

    else:
        print("Opción no válida")

# ---------------- INFORME FINAL ----------------

print("\n--- INFORME FINAL ---")
print(f"Pedidos confirmados: {len(pedidos_confirmados)}")
print(f"Pedidos cancelados: {len(pedidos_cancelados)}")

for codigo in ventas:
    pass
else:
    if not ventas:
        print("No hubo ventas")

if ventas:
    mas_vendido = max(ventas, key=ventas.get)
    print(f"Producto más vendido: {catalogo[mas_vendido]['nombre']}")
