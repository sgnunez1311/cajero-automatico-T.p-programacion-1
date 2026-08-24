
saldo = 50000
while True:
    print ("1. Consultar saldo")
    print ("2. Ingresar dinero.")
    print ("3. Retirar dinero.")
    print ("4. Salir.")
    opcion = input("¿Que desea hacer? ")

    match opcion:
        case "1":
           print(f"Tu saldo es: {saldo}")
          
        case "2":
           Ingreso = input("Ingrese la cantidad de dinero: ")
           while not Ingreso.isdigit():
               print("Error. Ingrese un digito")
               Ingreso = input("Ingrese la cantidad de dinero: ")
           Ingreso = int(Ingreso)
           saldo = saldo + Ingreso
           print (f"Su saldo es de: {saldo}")
              
        case "3":
           Retiro = input("Ingrese la cantidad de dinero a retirar: ")
           while not Retiro.isdigit():
               print("Error. Ingrese un digito")
               Retiro = input("Ingrese la cantidad de dinero a retirar: ")
           Retiro = int(Retiro)
           if Retiro > saldo:
               print("Error. Fondos insuficientes.")
           else:
               saldo = saldo - Retiro
               print (f"Su saldo es de: {saldo}")
        case "4":
           print("Saliendo...")
           break
        case _:
            print("Opcion incorrecta")
           
           