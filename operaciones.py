def leer_opcion():
    opcion = 0
    while opcion < 1 or opcion >6:
        try:
            opcion = int(input("Ingrese una opcion (1-6): "))
            if opcion < 1 or opcion > 6:
                print("Debe seleccionar una opción válida")
        except ValueError:
            print("Error : Debe ingresar un numero entero.")
    return opcion


def cupos_tipo(tipo):
    if tipo == 1 :
        print("cupos :")
    
def busqueda_precio(p_min, p_max):

    print("gg")

def  buscar_codigo(codigo):
    print("hghg")

def  actualizar_precio(codigo, nuevo_precio):
    print("jsdk")


def validar_codigo(valor):
    return valor != ""
    
def validar_nombre(valor):
    return valor != ""

def validar_acceso_piscina(valor):
    if valor == "s":
        "s" == True
    else:
        "n" == False

def agregar_plan(codigo, nombre, tipo, duracion, acceso_piscina, incluye_clases,horario, precio, cupos):
    
    nombre = input("ingrese el nombre")
    try:
        codigo = int(input("Ingrese el nuevo codigo : "))
    except ValueError:
        print("s")


    if not validar_codigo(codigo):
        print("error")

def eliminar_plan(codigo):
    # se le pide al usuario bucar el codigo que quiere eliminar usando buscar_codigo
    # si este codigo que el usuario esta buscando existe , eliminarlo en todos los diccionarios , retornar true
    # si no existe , retonar false
    print("eliminando")