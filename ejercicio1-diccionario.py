#Ejercicio 1: forma 2:
agenda = []

for x in range(3):
    nombre = input(f"Ingrese nombre {x+1}: ")
    while True:
        try:
            telefono = int(input(f"Ingrese teléfono {x+1}: "))
            if telefono > -1:
                contacto = {
                    "nombre": nombre,
                    "telefono": telefono
                }   
                break
            else:
                print("Numeros ingresados no pueden ser menores a 0")

        except:
            print("Ingrese solo numeros")
    
    agenda.append(contacto)

for x in agenda:
    print( x["nombre"], " -> " , x["telefono"] )
