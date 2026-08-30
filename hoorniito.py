temp = []

while True:
    temp_act = input("Ingrese la temperatura(Para salir escriba 'FIN'): ").strip().upper()
    
    if temp_act == "FIN":
        print("Finalizando")
        break

    if temp_act == "":
            print('La temperatura no puede estar vacia.')
            continue

    contador = 0
    digit = True
    for i in temp_act:
            if i == '.':
                contador += 1
            elif not i.isdigit():
                digit = False
                break
    if contador > 1 or not digit:
            print("Ingrese un numero entero o un decimal positivo.")
            continue

    temp_act = float(temp_act)

    if temp_act < 100 or temp_act > 500:
            print("¡ADVERTENCIA! Temperatura fuera de rango")
            temp.append(temp_act)
            continue
        
    temp.append(temp_act)
    print("Temperatura registrada")
    
        
print(f"Se registraron las temperaturas: {temp}")
#No supe hacer el codigo solo pero entendi lo que hizo usted profe.  pero hice que registre las temperaturas fuera de rango