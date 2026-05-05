while True:
    margarita = 0
    pepperoni = 0
    vegetariana = 0
    cuatro_quesos = 0
    total = 0
    cantidad_pizzas = 0
    envio = 2000

    while True:
        cantidad_pizzas = (margarita + pepperoni + vegetariana + cuatro_quesos)
        print("*"*40)
        print("---menu pizzeria---")
        print("1. pizza margarita: $7000")
        print("2. pizza pepperoni: $8500")
        print("3. pizza vegetariana: $8000")
        print("4. pizza 4 quesos: $9500")
        print("5. ver pedido")
        print("6. finalizar pedido")

        print(f"cantidad de pizzas: {cantidad_pizzas}")
        try:
            opcion = int(input("ingrese opcion: "))
        except ValueError:
            print("por favor ingrese un numero valido")
            continue

        match opcion:
            case 1:
                margarita += 1
                total += 7000
            case 2:
                pepperoni += 1
                total += 8500
            case 3:
                vegetariana += 1
                total += 8000
            case 4:
                cuatro_quesos += 1
                total += 9500
            case 5:
                if cantidad_pizzas == 0:
                    print("no hay pizzas en el pedido")
                else:
                    print("*"*40)
                    print("---pedido actual---")
                    print(f"pizza margarita: {margarita}")
                    print(f"pizza pepperoni: {pepperoni}")
                    print(f"pizza vegetariana: {vegetariana}")
                    print(f"pizza 4 quesos: {cuatro_quesos}")
                    print(f"total pizzas: {cantidad_pizzas}")
            case 6:
                break
            case _:
                print("opcion invalida, ingrese entre 1-6")

    if cantidad_pizzas > 0:
        codigo = input("codigo de delivery gratis: ")
        if codigo.lower() == "pizzagratis":
            envio = 0
        else:
            envio = 2000

        print("*"*40)
        print("---comprobante---")
        print(f"pizza margarita: {margarita}")
        print(f"pizza pepperoni: {pepperoni}")
        print(f"pizza vegetariana: {vegetariana}")
        print(f"pizza 4 quesos: {cuatro_quesos}")
        print("*"*40)
        print(f"subtotal pizzas: ${total}")
        print(f"costo envio: ${envio}")
        print(f"total a pagar: ${total + envio}")
    else:
        print("no se registro ningun pedido")

    opcion_final = input("1. registrar nuevo pedido  2. cerrar caja: ")
    if opcion_final == "2":
        break