espresso = 0
capuccino = 0
latte = 0
moka = 0
total = 0
Social_club = "no"
descuento = 0

while True:
    print("1-.Espresso: $1500")
    print("2-.Capuccino: $2500")
    print("3-.Latte: $2800")
    print("4-.Moka: $3000")
    print("5-.Salir/Continuar")
    total_productos = (espresso+capuccino+latte+moka)
    print("-"*40)
    print(f"Cantidad de productos: {total_productos}")
    print("-"*40)
    opciones = int(input("ingrese una opcion: "))
    match opciones:
        case 1:
            espresso += 1
            total += 1500
        case 2:
            capuccino += 1
            total += 2500   
        case 3:
            latte += 1
            total += 2800
        case 4:
            moka += 1
            total += 3000
        case 5:
            break
        case _:
            print("Opcion invalida, seleccione (1/5)")
        

while True:
    opcion_club = str(input("¿Forma parte del Club De Socios?: "))

    if opcion_club.lower() == "si":
        Social_Club = "Si"
        break
    elif opcion_club.lower() == "no":
        break
    else:
        print("Ingrese una opcion: Si o No")

while True:
    print("1-. Codigo promocional")
    print("2-. Salir/Continuar")
    opcion = int(input("Ingrese una opccion: "))

    if opcion == 1:
        while True:
            print("-"*40)
            codigo = str(input("Ingrese el codigo promocional: "))
            print("-"*40)

            if codigo.lower() == "coffeelover":
                descuento = (total*0.15)
                total_pago = (total-descuento)
            elif codigo.lower() == "x":
                break
            else: 
                print("Codigo invalido, si desea regregar presione X")
    elif opcion == 2:
        break
    else:
        print("Opcion invalida: seleccione una opcion (1/2)")

if descuento > 0:
    print("-"*40)
    print(f"Espresso: {espresso}")
    print(f"Espresso: {capuccino}")
    print(f"Espresso: {latte}")
    print(f"Espresso: {moka}")
    print("-"*40)
    print(f"¿Forma parte del club?: {Social_club}")
    print(f"Total: {total}")
    print(f"Descuento: {descuento}")
    print(f"Total a pagar: {total_pago}")
elif descuento == 0:
    print("-"*40)
    print(f"Espresso: {espresso}")
    print(f"Espresso: {capuccino}")
    print(f"Espresso: {latte}")
    print(f"Espresso: {moka}")
    print("-"*40)
    print(f"¿Forma parte del club?: {Social_club}")
    print(f"Total: {total}")
