estudiantes = []
notas = []

#notas = {
#"Pedro": [5.0, 6.0, 4.5],
#}

menu="""
1. Agregar estudiante
2. Agregar nota
3. Mostrar estudiantes
4. Mostrar promedio de un estudiante
5. Mostrar todos los promedios
6. Salir
"""

while True:
    print(menu)
    opc = input("Elija una opcion")
    if opc == "1":
        print("Agregar estudiante")
        nom = input("Agregue un estudiante")
        estudiantes[nom]=""

    elif opc == "2":

        buscar = input("Indique el estudiante que desea para ponerle la nota")
        if buscar == estudiantes:
            while True:
                try:
                    nota=float(input("Agregue nota"))
                    estudiantes[buscar]=nota
                    
                    
                    #y=estudiantes.index(buscar)
                    #notas.insert(y,nota)
                except:
                    print("Error! Ingrese numeros")
        else:
            print("Estudiante no encontrado")
    elif opc == "3":
        for x in estudiantes:
            print(x)

    elif opc == "4":
        search = input("Indique el estudiante que desea mostrar su promedio")
        if search in estudiantes:
            
        else:


        pass
    elif opc == "5":
        pass
    elif opc == "6":
        print("Salir")
        exit()
    else:
        print("Numero no existe, seleccione del 1-5")