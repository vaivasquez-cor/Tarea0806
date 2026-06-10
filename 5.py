#mayor y menor
acumulador=0

lista=[]

for x in range (8):
    while True:
        try:
            num = int(input("Ingrese numero"))
            lista.append(num)
            if num > acumulador:
                acumulador=num
                break
            else:
                break
        except:
            print("")
lista.sort()
#print(lista)
print("Numero menor es", lista[0])
print("Numero mayor es", lista[-1])
