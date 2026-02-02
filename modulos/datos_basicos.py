from datetime import datetime,time

def hora_consulta ():

    # Solicita la entrada de una hora en un formato concreto para luego enviarla al comparador, con 3 oportunidades, si falla enviara None 
    
    for i in range(1,4):
        try:   
            hora_consulta = datetime.strptime(input('ingrese una hora para iniciar la busqueda (hh:mm): '),"%H:%M")
            return hora_consulta
        except ValueError:
            if i == 2:
                print('Este es el ultimo intento')
    return None

def escoger_asientos (tupla_recibo):

    # Recibe la cantidad de asientos y permite seleccionar el numero de cada asiento segun los asientos disponibles

    respuesta = tupla_recibo[0]
    asientos_disponibles = tupla_recibo[1]
    asientos_seleccionado = []
    contador_respuesta = 0
        
    while contador_respuesta < respuesta:
        try:
            asiento = int(input('Ingrese el numero se asiento: '))
            if asiento not in asientos_disponibles or asiento in asientos_seleccionado:
                raise ValueError
            else:
                asientos_seleccionado.append(asiento)
                contador_respuesta +=1
        except ValueError:
            print('Formato invalido o asiento no esta disponible')
    return asientos_seleccionado

def respuesta_asientos(respuesta,diccionario_opciones):

    # Retoma el diccionario con los indices/asientos disponibles y la respuesta previamente validada
    # para escoger la cantidad de asientos a adquirir

    print('Los asientos disponibles son: ')
    asientos_disponibles = diccionario_opciones[respuesta]
    print(asientos_disponibles)

    for i in range(3):
        try:
            respuesta = int(input('Ingrese la cantidad de asientos que desea adquirir: '))
            if respuesta > len(asientos_disponibles):
                raise ValueError
            else:
                return respuesta, asientos_disponibles
        except ValueError:
            if i == 2:
                print('Ha superado la cantidad de intentos')
            else:
                print('formato invalido o la cantidad de asientos es superior a los disponibles')
                print('Por favor verifique la cantidad de asientos o formato de ingreso')
    
    return None

def respuesta_asientos_quitar(respuesta,diccionario_opciones):

    # Omonima a la anterior, solo que ahora el diccionario contiene las reservas registradas


    print('Los asientos reservados son: ')
    asientos_disponibles = diccionario_opciones[respuesta]
    print(asientos_disponibles)

    for i in range(3):
        try:
            respuesta = int(input('Ingrese la cantidad de asientos que desea liberar: '))
            if respuesta > len(asientos_disponibles):
                raise ValueError
            else:
                return respuesta, asientos_disponibles
        except ValueError:
            if i == 2:
                print('Ha superado la cantidad de intentos')
            else:
                print('formato invalido o la cantidad de asientos es superior a los disponibles')
                print('Por favor verifique la cantidad de asientos o formato de ingreso')
    
    return None