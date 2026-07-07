from operaciones import *

planes = { #nombre_plan  #plan    #mes     #accs #clss  #horario
'F001': ['Plan Básico', 'mensual', 1, False, False, 'libre'],
'F002': ['Plan Full', 'mensual', 1, True, True, 'libre'],
'F003': ['Plan Estudiante', 'trimestral', 3, False, True,'tarde'],
'F004': ['Plan Senior', 'trimestral', 3, True, False, 'mañana'],
'F005': ['Plan Anual Pro', 'anual', 12, True, True, 'libre'],
'F006': ['Plan Nocturno', 'mensual', 1, False, True, 'noche'],
}

inscripciones = {
'F001': [14990, 30],
'F002': [22990, 10],
'F003': [39990, 0],
'F004': [35990, 6],
'F005': [159990, 2],
'F006': [18990, 15],
}

continuar = True
while continuar:
    print("========== MENÚ PRINCIPAL ==========")
    print("1. Cupos por tipo de plan")
    print("2. Búsqueda de planes por rango de precio")
    print("3. Actualizar precio de plan")
    print("4. Agregar plan")
    print("5. Eliminar plan")
    print("6. Salir")
    print("=====================================")

    opcion = leer_opcion()

    if opcion == 1:
        print("Cupos por tipo de plan")
        tipo = input("Ingrese el tipo de plan a consultar : ").strip().lower()


    elif opcion == 2:

        print("Busqueda de planes por rango de precio")
        try:
            precio_minimo = int(input("Ingrese precio minimo : "))
            precio_maximo = int(input("Ingrese precio maximo : "))
        except ValueError:
            print("Debe ingresar valores enteros.")
        else:
            print("planes")


    elif opcion == 3:
        print("Actualizar precio de plan")
        codigo_plan =int(input("Ingrese el codigo del plan: "))
        precio_nuevo = int(input("Ingrese nuevo precio : "))





    elif opcion == 4:
        print("Agregar plan")
        codigo_plan = int(input("ingrese el codigo del plan : "))
        tipo = input("ingrese tipo (mensual / trimetral / anual): ")
        duracion = int(input("ingrese duracion (meses) : "))
        piscina = input("¿incluye acceso a piscina? (s/n) : ")
        clases = input("¿Inclute clases grupales? (s/n) : ")
        horario = input("Ingrese horario : ")
        precio = int(input("Ingrese precio : "))
        cupos = int(input("Ingrese cupos : "))


    elif opcion == 5:
        print("Eliminar plan")
        eliminar_plan()

    else:
        continuar = False
print("Programa finalizado.")