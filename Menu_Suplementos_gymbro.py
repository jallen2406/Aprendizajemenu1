proteina_whey = 0
creatina = 0
pre_entreno = 0
shaker = 0
total = 0
cantidad_producto = 0
descuento = 0

while True:
    cantidad_producto = (proteina_whey + creatina + pre_entreno + shaker)
    print("*"*40)
    print("---Menu Suplementos Deportivos---")
    print("1. Proteína Whey (1kg): $25000")
    print("2. Creatina (300g): $18000")
    print("3. Pre-entreno: $15000")
    print("4. Shaker (Vaso mezclador): $4000")
    print("5. Ver carrito")
    print("6. Salir/Continuar")

    print(f"Cantidad de productos: {cantidad_producto}")
    opcion_menu = int(input("Ingrese una opción: "))

    match opcion_menu:
        case 1:
            proteina_whey += 1
            total += 25000
        case 2:
            creatina += 1
            total += 18000
        case 3:
            pre_entreno += 1
            total += 15000
        case 4:
            shaker += 1
            total += 4000
        case 5:
            if cantidad_producto == 0:
                print("Para mostrarte el carrito necesito que selecciones productos")
            else:
                print("*"*40)
                print("---CARRITO---")
                print(f"Proteina Whey: {proteina_whey}")
                print(f"Creatina: {creatina}")
                print(f"Pre-entreno: {pre_entreno}")
                print(f"Shaker: {shaker}")
                print(f"Total de productos: {cantidad_producto}")
        case 6:
            break
        case _:
            print("Opción invalida, ingrese entre (1/6)")

if cantidad_producto > 0:
    print("---Codigo de Auspiciador---")
    codigo = str(input("Ingrese el codigo(presione Enter si no tiene): "))
    if codigo.lower() == "fuerza10":
        descuento = total * 0.10
    else:
        descuento = 0


    print("*"*40)
    print("---BOLETA---")
    print(f"Proteina Whey: {proteina_whey}")
    print(f"Creatina: {creatina}")
    print(f"Pre-entreno: {pre_entreno}")
    print(f"Shaker: {shaker}")
    print("*"*40)
    print(f"Subtotal por pagar: {total}")
    print(f"Descuento por codigo: {descuento}")
    print(f"TOTAL: {total - descuento}")