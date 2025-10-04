# estudiantes 
N = int(input("Ingrese la cantidad de estudiantes: ")) # ingreso el numero de estudiantes 

suma = 0 #la suma de notas inicia en 0

for i in range(N):
    nota = float(input(f"Ingrese la nota del estudiante {i+1}: "))
    suma += nota  # acumular

promedio = suma / N #calculo el promedio 


print(f"El promedio general es: {promedio:.2f}") #aqui sale con dos decimales 