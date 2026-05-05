entrada_adulto = 0
entrada_niño = 0
combo_cabritas = 0
combo_nachos = 0
total_entradas1 = 0
total_combos = 0
cantidad_producto = 0
descuento = 0

while True:
    while True:
        cantidad_producto = (entrada_adulto + entrada_niño + combo_cabritas + combo_nachos)
        print("*"*40)
        print("---Menu---")
        print("1.-Entrada Adulto: $4000")
        print("2-.Entrada Niño: $2500")
        print("3-.Combo Cabritas + Bebida: $3500")
        print("4-.Combo Nachos + Bebida: $4500")
        print("5-.ver carrito")
        print("6-.Salir/Continuar")

        print(f"Cantidad de productos: {cantidad_producto}")
        opcion_menu1 = int(input("Ingrese una opcion: "))

        match opcion_menu1:
            case 1:
                entrada_adulto += 1
                total_entradas1 += 4000
            case 2:
                entrada_niño += 1
                total_entradas1 += 2500
            case 3:
                combo_cabritas += 1
                total_combos += 3500
            case 4:
                combo_nachos += 1
                total_combos += 4500
            case 5:
                if cantidad_producto == 0:
                    print("Para mostrarte el carro necesito que selecciones productos")
                else:
                    print(f"*"*40)
                    print("---CARRITO---")
                    print(f"Entrada Adulto: {entrada_adulto}")
                    print(f"Entrada Niño: {entrada_niño}")
                    print(f"Combo Cabritas: {combo_cabritas}")
                    print(f"Combo Nachos: {combo_nachos}")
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
                        if codigo.lower() == "estudiante2024":
                            descuento = (total_entradas1*0.20)
                            total_entradas = (total_entradas1-descuento)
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
        subtotal = (total_entradas1+total_combos)
        total = (total_entradas+total_combos)
        print(f"*"*40)
        print("---CARRITO---")
        print(f"Entrada Adulto: {entrada_adulto}")
        print(f"Entrada Niño: {entrada_niño}")
        print(f"Combo Cabritas: {combo_cabritas}")
        print(f"Combo Nachos: {combo_nachos}")
        print(f"Total de productos: {cantidad_producto}")
        print("*"*40)
        print(f"Total: {subtotal}")
        print(f"Descuento: {descuento}")
        print(f"Total a pagar: {total}")
    elif descuento == 0:
        total = (total_entradas1+total_combos)
        print(f"*"*40)
        print("---CARRITO---")
        print(f"Entrada Adulto: {entrada_adulto}")
        print(f"Entrada Niño: {entrada_niño}")
        print(f"Combo Cabritas: {combo_cabritas}")
        print(f"Combo Nachos: {combo_nachos}")
        print(f"Total de productos: {cantidad_producto}")
        print("*"*40)
        print(f"Total a pagar: {total}")
    
    
    continuar = input("¿Desea realizar otra compra? (si/no): ").lower()
    if continuar != "si":
        break

