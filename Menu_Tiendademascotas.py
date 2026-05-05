alimento_perro = 0
alimento_gato = 0
arena_sanitaria = 0
Juguete = 0
total = 0
cantidad_producto = 0
descuento = 0


while True:
    cantidad_producto = (alimento_perro+alimento_gato+arena_sanitaria+Juguete)
    print("*"*40)
    print("---Menu---")
    print("1.-Saco Alimento Perro (10kg): $15000")
    print("2-.Saco Alimento Gato (5kg): $12000")
    print("3-.Arena Sanitaria: $8000")
    print("4-.Juguete interactivo: $4500")
    print("5-.ver carrito")
    print("6-.Salir/Continuar")

    print(f"Cantidad de productos: {cantidad_producto}")
    opcion_menu1 = int(input("Ingrese una opcion: "))

    match opcion_menu1:
        case 1:
            alimento_perro += 1
            total += 15000
        case 2:
            alimento_gato += 1
            total += 12000
        case 3:
            arena_sanitaria += 1
            total += 8000
        case 4:
            Juguete += 1
            total += 4500
        case 5:
            if cantidad_producto == 0:
                print("Para mostrarte el carro necesito que selecciones productos")
            else:
                print(f"*"*40)
                print("---CARRITO---")
                print(f"Saco Alimento Perro: {alimento_perro}")
                print(f"Saco Alimento Gato: {alimento_gato}")
                print(f"Arena Sanitaria: {arena_sanitaria}")
                print(f"Juguete interactivo: {Juguete}")
                print(f"Total de productos: {cantidad_producto}")
        case 6:
            break
        case _:
            print("Opcion invalida, ingrese entre (1/6)")

if cantidad_producto>0:
    while True:
        print("---Codigo Promocional---")
        opcion_codigo = str(input("¿Tiene Codigo promocional?: "))

        if opcion_codigo.lower() == "si":
                
                while True:
                    print("---Codigo---")
                    codigo = str(input("Ingrese el codigo: "))
                    if codigo.lower() == "michidog":
                        descuento += 3000
                        total_producto = (total-descuento)
                        break
                    elif codigo.lower() == "x":
                        break
                    else:
                        print("Codigo invalido, Ingrese X para volver al menu")

        elif opcion_codigo.lower() == "no":
            break
        else:
            print("Ingrese un Si o No")
    
    
        break

if descuento > 0:
    print(f"*"*40)
    print("---CARRITO---")
    print(f"Saco Alimento Perro: {alimento_perro}")
    print(f"Saco Alimento Gato: {alimento_gato}")
    print(f"Arena Sanitaria: {arena_sanitaria}")
    print(f"Juguete interactivo: {Juguete}")
    print(f"Total de productos: {cantidad_producto}")
    print("*"*40)
    print(f"Total: {total}")
    print(f"Descuento: {descuento}")
    print(f"Total a pagar: {total_producto}")
elif descuento == 0:
    print(f"*"*40)
    print("---CARRITO---")
    print(f"Saco Alimento Perro: {alimento_perro}")
    print(f"Saco Alimento Gato: {alimento_gato}")
    print(f"Arena Sanitaria: {arena_sanitaria}")
    print(f"Juguete interactivo: {Juguete}")
    print(f"Total de productos: {cantidad_producto}")
    print("*"*40)
    print(f"Total a pagar: {total}")