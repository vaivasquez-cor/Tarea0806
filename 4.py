#promedio de numeros
numeros=[]
acumulador=0

for x in range (5):
    while True:
        try:
            num = int(input("Ingrese un numero"))
            break
        except:
            print("Error! Necesita ingresar un numero")
    numeros.append(num)
    acumulador+=num

#lista

print("Suma:",acumulador)
print("Promedio:",acumulador/5)