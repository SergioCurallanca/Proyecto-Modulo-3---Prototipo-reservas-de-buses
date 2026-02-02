from modulos.validaciones import verificador_entrada_dicc
from modulos.funciones_utiles import crear_asientos

def rutas_disponibles (dic_rutas):

    # Esta función crea un diccionario de opciones a partir del diccionario que contiene las rutas de los buses

    print('Las rutas dosponibles son: ')
    dicc_respuesta = {}
    for contador,(indice,elemento) in enumerate(dic_rutas.items(),1):
        print(f'{contador} {indice}, Origen : {elemento['Origen']}, Destino: {elemento['Destino']} a {elemento['Precio']}')
        dicc_respuesta[contador] = indice

    # Este diccionario sera enviado a un verificador de entrada

    respuesta = verificador_entrada_dicc(dicc_respuesta)

    if respuesta == None:

        return None
    
    else:

        return dicc_respuesta[respuesta]
    
    # Retornara None si la respeusta no se pudo validar para manejarla desde el flujo del programa

def viajes_disponibles(hora,ruta_consultar,dic_rutas):

    # Recibe la hora a consultar, y por un lado imprime en consola los viajes disponibles por ruta con su respectiva clave
    # pero crea un diccionario con la clave de cada viaje y los asientos disponibles
     
    contador_coincidencias = 0
    dicc_asientos = {}

    for indice,elemento in dic_rutas[ruta_consultar]['Itinerario'].items():
            
        asientos = crear_asientos(elemento['Bus'])
        # crea una lista con la capacidad completa del bus
        set_asientos = set(asientos)
        set_reservas = set(elemento['Reservas'])
        asientos_disponibles = set_asientos - set_reservas

        if hora.time() < elemento['Salida'] and len(asientos_disponibles) > 0:
            # Tomara solo los viajes que saldran despues de la hora a consultar, no a la misma hora 
            print(f'{indice}, Salida {elemento['Salida']} Llega {elemento['Llegada']} Bus-tipo: {elemento['Bus']['tipo']} Pisos: {elemento['Bus']['Pisos']}')

            if set_reservas == set():
                print(f'Cupos {len(set_asientos)}')
                dicc_asientos[indice] = set_asientos
                contador_coincidencias +=1

            else: 
                print('Asientos disponibles: ')
                print(f'Cupos {len(asientos_disponibles)}')
                dicc_asientos[indice] = asientos_disponibles
                contador_coincidencias += 1

    if contador_coincidencias == 0:
        print('No hay viajes disponibles')
        return None

    return dicc_asientos

def obtener_ruta_por_viaje (hora, ruta_empresa,dic_rutas):

    # Igual que la anterior solo que filtra que la hora sea exactamente la misma y guarda mas de una coincidencia posible

    dic_coincidencias = {}
    lista_con_horas = []
    hora_seleccionada = hora

    for elemento in dic_rutas[ruta_empresa]['Itinerario'].items():
        hora_salida = elemento[1]['Salida']
        lista_con_horas.append(hora_salida)
    
    if hora_seleccionada.time() not in lista_con_horas:
        print('No hay ningun viaje con salida a esa hora, por favor verifique en la boleta')
        return None

  
    for indice,elemento in dic_rutas[ruta_empresa]['Itinerario'].items():
        if hora.time() == elemento['Salida']:
            print(f'{indice}, Salida {elemento['Salida']} Llega {elemento['Llegada']} Bus-tipo: {elemento['Bus']['tipo']} Pisos: {elemento['Bus']['Pisos']}')
            dic_coincidencias[indice] = elemento['Reservas']
        
    return dic_coincidencias