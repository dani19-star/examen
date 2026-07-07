def mostrar_menu():
    print("========== MENÚ PRINCIPAL ==========")
    print("1. Cupos por tipo de plan")
    print("2. Búsqueda de planes por rango de precio")
    print("3. Actualizar precio de plan")
    print("4. Agregar plan")
    print("5. Eliminar plan")
    print("6. Salir")
    print("=====================================")

def leer_opcion():
    opcion = 0
    while opcion <1 or opcion > 6:
        try:
            opcion=int(input("Seleccione una opcion (1-6): "))
            if opcion < 1 or opcion >6:
                print("Debe seleccionar una opción válida.")
        except ValueError:
            print("Error : Debe ingresar un numero entero.")
    return opcion

def validar_precio(valor):
    return valor > 0
def validar_cupos(valor):
    return valor >= 0
def validar_horario(valor):
    return valor != ""
def validar_duracion_meses(valor):
    return valor > 0
def validar_nombre_plan(valor):
    return valor.strip() != ""



def cupos_tipo(tipo):
    tipo = input("Eliga el tipo de plan : ").strip().lower()
    tipo