
total = 0
hamburguesa = 4500
papa = 2000
bebida = 1500
vuelto = 0
while True:
    print ("1. Agregar Hamburguesa ($4500)")
    print ("2. Agregar Papas Fritas ($2000)")
    print ("3. Agregar Bebida ($1500)")
    print ("4. Pagar el pedido (Cierra el ticket)")
    print ("5. Cancelar pedido y salir.")
    
    opcion = input("¿Que desea hacer? ")

    match opcion:
        case "1":
            print("Se agrego una hamburguesa")
            total = total + hamburguesa
            print(f"El total a pagar es de : {total}")
        case "2":
            print("Se agrego una papas fritas")
            total = total + papa
            print(f"El total a pagar es de : {total}")
        case "3":
            print("Se agrego una bebida")
            total = total + bebida
            print(f"El total a pagar es de : {total}")
        case "4":
            print(f"Pagando un total de: {total}")
            ingreso = input("Ingrese la cantidad con la que paga: ")
            while not ingreso.isdigit():
                ingreso = input("Error. Ingrese la cantidad con la que paga: ")
            ingreso = int(ingreso)
            total = total - ingreso
            while total > 0:
                print(f"Le falta pagar: {total}")
                ingreso = int(input("Ingrese la cantidad con la que paga: "))
                total = total - ingreso
            if total == 0:
                print("Gracias por su compra.")
            if total < ingreso:
                vuelto = (total * (-1)) 
                print(f"Tu vuelto es de: {vuelto}")
                total = 0
        case "5":
            print("Gracias por su compra. Saliendo...")
            break
        case _:
            print("Opcion incorrecta")