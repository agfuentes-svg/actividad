juvenil = 0
adulto = 0
senior = 0
cantidad = 0
while True:
    try:
        cantidad = int(input("Ingrese cantidad de futbolistas: "))
        if cantidad > 0:
            break
        else: print("Ingrese una cantidad mayor a 0.")
    except:
        print("Ingrese solamente numeros")
for f in range (cantidad):
    while True:
        nombre = input("Ingrese el nombre: ")
        largo = len(nombre)
        numeros = sum(1 for c in nombre if c.isdigit())
        if largo >= 6 and numeros == 0 and nombre.isalpha():
            break
        else:
            print("Minimo 6 letras, sin espacios ni numeros")
    while True:
        posicion = input("Ingrese posicion del jugador: ")
        largo = len(posicion)
        numeros = sum(1 for c in posicion if c.isdigit())
        if largo >= 7 and numeros == 0 and posicion.isalpha():
            break
        else:
            print("Minimo 6 letras, sin espacios ni numeros")
    while True:
        try:
            edad = int(input("Ingrese edad del jugador: "))
            if edad >= 11 and edad <= 68:
                break
            else: 
                print("Edad debe estar entre 11 y 68")
        except:
            print("Solo ingresar numeros")
    if edad >= 11 and edad <= 17:
        juvenil += 1
    elif edad >= 18 and edad <= 32:
        adulto += 1
    else:
        senior += 1
print("Fin del proceso")
print(f"Total de futbolistas: {cantidad}\nTotal Juvenil: {juvenil}\nTotal Adulto: {adulto}\nTotal Senior: {senior}")