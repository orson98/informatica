numeros = []
for i in range(5):
    #crea una lista y agrega con append
    n = int(input("ingresa el numero : "))
    numeros.append(n)

cuadrados = []
for n in numeros:
    #append agrega numeros a la lista y al cuadrado
    cuadrados.append(n**2)
    

print("lista original : ",numeros)#imprmir  lista original 
print("lista de cuadrados  : " , cuadrados)
#len -- son los numeros de elementos y sum es suma los numeros
print("promedio es : ",sum(numeros)/len(numeros))


