estudiantes=[]

menu= """
1. Agregar estudiante
2. Buscar estudiante
3. Eliminar estudiante
4. Mostrar estudiantes
5. Salir
"""

while True:
    print(menu)
    opc = input("Seleccione opcion")
    if opc =="1":
        print("Agregar estudiante")

        nombre=input("Agregue estudiante")
        estudiantes.append(nombre)

    elif opc == "2":
        
        print("Buscar estudiante")
        buscar = input("Ingrese nombre de estudiante a buscar")
        if buscar in estudiantes:
            y=estudiantes.index(buscar)
            print("Estudiante encontrado, su numero de lista es:", y )
        else:
            print("Estudiante no encontrado")
        
    elif opc == "3":
        print("Eliminar estudiante")
        eliminar = input("Ingrese nombre de estudiante a buscar")
        if eliminar in estudiantes:
            estudiantes.remove(eliminar)
        else:
            print("Estudiante no encontrado")
    elif opc == "4":
        #print(estudiantes)

        for x in estudiantes:
            print(x)

    elif opc == "5":
        print("Salir")
        exit()
    else:
        print("Numero no encontrado, seleccione uno del 1-5")