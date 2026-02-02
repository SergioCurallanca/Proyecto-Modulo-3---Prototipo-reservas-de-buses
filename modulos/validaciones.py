def entrar_salir ():
    menu_opciones = {
        1: 'Entrar',
        2: 'Salir'
    }
    print('Si desea volver al menu principal o salir del programa digita 1')
    print('Si desea ingresar al programa o retornar al ultimo punto de control presione 2')
    respuesta = verificador_entrada_dicc(menu_opciones)
    if respuesta is None:
        print('Ha fallado demasiados intentos, el programa se cerrara')
        return None
    return respuesta

def verificador_entrada_dicc (diccionario):
    # Es una funcion multiproposito, que toma un diccionario creado en un formato donde sus indices seran la respuesta valida
    try:
        entrada = int(input('Ingrese su entrada: '))
        if entrada in diccionario:
            return entrada
        else:
            raise ValueError
               
    except ValueError:
        for i in range(1,4):
            try:
                entrada = int(input('Su ingreso fue en el formato incorrecto, por favor ingrese su respuesta: '))
                if entrada in diccionario:
                    return entrada
                else:
                    raise ValueError
            except ValueError:
                print(f'este es el intento {i} de 3')

def primer_menu_caja ():
        menu = {
        1: 'Comprar un boleto',
        2: 'Anulasión'
        }

        print('Por favor siguiendo el siguiente formato escoja que desea hacer')
        for indice,elemento in menu.items():
            print(f'{indice} / {elemento}')
        respuesta = verificador_entrada_dicc(menu)
        return respuesta

def confirma_adquisicion (tabla_reserva,ruta,viaje,dic_rutas):
    respuesta_tipo = {
        1: 'Si',
        2: 'No'
    }
    print('Sus reservas son: ')
    print(tabla_reserva)
    print('Desea confirmar? (si:1/no:2)')
    respuesta = verificador_entrada_dicc(respuesta_tipo)
    if respuesta == 1:
        print('si')
        tabla_a = dic_rutas[ruta]['Itinerario'][viaje]['Reservas']
        tabla_a.extend(tabla_reserva)
        print(tabla_a)
    elif respuesta == 2:
        print('Fin')
    else:
        print('Error de digitación')

def quitar_reserva_verificador (dic_rutas, ruta_escogida, opcion):

    # Verifica que la opcion escogida cuenta con reservas pendientes, tomando el diccionario con las rutas, la ruta 
    # y a partir de itineriario, busca con el indice obtenido por las reservas registradas

    rutas_disponibles = dic_rutas
    ruta_escogida = ruta_escogida
    opcion_escogida = opcion
    reservas_opcion = rutas_disponibles[ruta_escogida]['Itinerario'][opcion_escogida]['Reservas']

    if reservas_opcion == []:
        print('Verifique bien la ruta, esta no se encuentra con reservas pendientes')
        return 2
    else:
        print('Ahora seleccionaremos los asientos a quitar')
        return 1

def confirma_eliminacion (tabla_asientos,ruta,viaje,dic_rutas):
    respuesta_tipo = {
        1: 'Si',
        2: 'No'
    }
    print('El/Los asiento/s seleccionado/s son: ')
    print(tabla_asientos)
    print('Desea confirmar? (si:1/no:2)')
    respuesta = verificador_entrada_dicc(respuesta_tipo)
    if respuesta == 1:
        print('si')
        tabla_reservas = dic_rutas[ruta]['Itinerario'][viaje]['Reservas']
        tabla_elminar = tabla_asientos
        set_tabla_reservas = set(tabla_reservas)
        set_tabla_eliminar = set(tabla_elminar)
        actualizacion_set = set_tabla_reservas - set_tabla_eliminar
        actualizacion_tabla = list(actualizacion_set)
        tabla_reservas.clear()
        tabla_reservas.extend(actualizacion_tabla)
        print(tabla_reservas)
    
    elif respuesta == 2:
        print('Fin')
    else:
        print('Error de digitación')
