def crear_asientos (bus):
    return [i for i in range(1,(int(bus['Capacidad'])+1))]
def menu_bienvenida ():
    print('Bienvenido a este prototipo de programa, este a su ves simula una caja de una empresa de bus')