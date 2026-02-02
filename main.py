from datetime import datetime,time
from modulos import primer_menu_caja,rutas_disponibles,hora_consulta,viajes_disponibles,verificador_entrada_dicc,respuesta_asientos,escoger_asientos,confirma_adquisicion,obtener_ruta_por_viaje,quitar_reserva_verificador,respuesta_asientos_quitar,confirma_eliminacion,entrar_salir

buses_compañia = {
    'Bus_Semi_1':{'Patente':'Patente_Bus_1','tipo':'Semi-Cama','Capacidad':'46','Pisos':'1-piso'},
    'Bus_Semi_2':{'Patente':'Patente_Bus_2','tipo':'Semi-Cama','Capacidad':'46','Pisos':'1-piso'},
    'Bus_Semi_3':{'Patente':'Patente_Bus_3','tipo':'Semi-Cama','Capacidad':'100','Pisos':'2-piso'},
    'Bus_Semi_4':{'Patente':'Patente_Bus_4','tipo':'Semi-Cama','Capacidad':'100','Pisos':'2-piso'},
}
itinerario_1 = {
    1:{'Salida': time(6,0),'Llegada':time(8,0),'Bus':buses_compañia['Bus_Semi_1'],'Reservas':[5,46,9]},
    2:{'Salida': time(10,0),'Llegada':time(12,0),'Bus':buses_compañia['Bus_Semi_2'],'Reservas':[]},
    3:{'Salida': time(14,0),'Llegada':time(16,0),'Bus':buses_compañia['Bus_Semi_2'],'Reservas':[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44]},      
    4:{'Salida': time(6,0),'Llegada':time(8,0),'Bus':buses_compañia['Bus_Semi_1'],'Reservas':[35,36,37,38]},
}

itinerario_1_r = {
    1:{'Salida': time(6,0),'Llegada':time(8,0),'Bus':buses_compañia['Bus_Semi_3'],'Reservas':[]}
}

rutas_buses = {
    'Ruta_1':{'Origen':'Punto_A','Destino':'Punto_B','Itinerario':itinerario_1,'Precio':5000},
    'Ruta_1_R':{'Origen':'Punto_B','Destino':'Punto_A','Itinerario':itinerario_1_r,'Precio':5000}
}


def comprar ():

    ruta_empresa = rutas_disponibles(rutas_buses)
    if ruta_empresa is None:
        print('Ha fallado demasiados intentos o hay un problema inesperado, sera regresado al menu')

        return 0
    
    hora_actual = hora_consulta()
    
    if hora_actual is None:
        print('Ha fallado demasiados intentos o hay un problema inesperado, sera regresado al menu')

        return 0
    
    dic_indice_asientos = viajes_disponibles(hora_actual,ruta_empresa,rutas_buses)
    
    if dic_indice_asientos is None:
        print('Ha fallado demasiados intentos o hay un problema inesperado, sera regresado al menu')

        return 0
    
    print('Escoja su ruta por favor')
    
    viaje_seleccionado = verificador_entrada_dicc(dic_indice_asientos)
    
    if viaje_seleccionado is None:
        print('Ha fallado demasiados intentos o hay un problema inesperado, sera regresado al menu')

        return 0
    
    cantidad_asientos = respuesta_asientos(viaje_seleccionado,dic_indice_asientos)
    
    if cantidad_asientos is None:
        print('Ha fallado demasiados intentos o hay un problema inesperado, sera regresado al menu')

        return 0
    
    n_asiento = escoger_asientos(cantidad_asientos)

    confirma_adquisicion(n_asiento,ruta_empresa,viaje_seleccionado,rutas_buses)

    return 1
    


def eliminar ():

    ruta_empresa = rutas_disponibles(rutas_buses)

    if ruta_empresa is None:
        print('Ha fallado demasiados intentos o hay un problema inesperado, sera regresado al menu')
        return 0
    
    hora = hora_consulta()
    
    if hora is None:
        print('Ha fallado demasiados intentos o hay un problema inesperado, sera regresado al menu')
        return 0
    
    dic_opcion_asiento = obtener_ruta_por_viaje(hora,ruta_empresa,rutas_buses)
    
    if dic_opcion_asiento is None:
        print('Volveras al menu principal')
        return 0
    
    opcion = verificador_entrada_dicc(dic_opcion_asiento)
    check = quitar_reserva_verificador(rutas_buses,ruta_empresa,opcion)
    
    if check is None:
        print('Ha fallado demasiados intentos o hay un problema inesperado, sera regresado al menu')
        return 0
    
    elif check == 2:
        print('Retornaras al Menu')
        return 0
    
    elif check == 1:
        n_asientos = respuesta_asientos_quitar(opcion,dic_opcion_asiento)
    
  
    
    if n_asientos is None:
        print('Ha fallado demasiados intentos o hay un problema inesperado, sera regresado al menu')
        return 0

    asiento_escogidos = escoger_asientos(n_asientos)
    confirma_eliminacion(asiento_escogidos,ruta_empresa,opcion,rutas_buses)

    return 1


def menu ():

    switch = 0

    while switch == 0:
        escoge_main = primer_menu_caja()
        if escoge_main is None:
            print('Ha fallado demasiadas veces al digitar, sera devuelto al meno principal')
            switch = 1
        elif escoge_main == 1:
            switch = comprar()
        elif escoge_main == 2:
            switch = eliminar()
    
    return 0

def main ():

    switch = 0

    while switch == 0:
        iniciador = entrar_salir()
        if iniciador is None or iniciador == 1:
            switch = 1
        elif iniciador == 2:
            switch = menu()


main()

    
