entradas = 200
devolver = 0
comprar = 0
ciclo = True
while ciclo:
    print('''
        1) Entradas disponibles
        2) Comprar entradas
        3) Devolver entradas
        4) Informes
        5) Salir
        ''')
    try:
        op = int(input("Ingrese opcion: "))
        match op:
            case 1:
                print(f"Entradas disponibles: {entradas}")
            case 2:
                while True:
                    try:
                        cantidad_entradas = int(input("Cuantas entradas: "))
                        if entradas >= cantidad_entradas and cantidad_entradas > 0 and cantidad_entradas <= 15:
                            break
                        else:
                            print("La cantidad debe ser menor al stock y no mas de 15")
                    except:
                        print("Solo numeros")
                entradas -= cantidad_entradas
                vendidas += cantidad_entradas
            case 3:
                while True:
                    try:
                        dev = int(input("Cantidad a devolver: "))
                        if dev > 0 and dev <= 10:
                            break
                        else:
                            print("Se pueden devolver entre 1 y 10")
                    except:
                        print("Solo numeros")
                entradas += dev
                devueltas += dev
            case 4:
                print("Informe")
                print(f"Total entradas disponibles: {entradas}")
                print(f"Vendidas: {vendidas}")
                print(f"Devueltas: {devueltas}")
            case 5:
                ciclo = False
    except:
        print("Solo numeros")