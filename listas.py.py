#lista
def analisis_notas (notas):
    print (f"La nota mas alta es {max(notas)}")
    print (f"La nota mas baja es {min(notas)}")

notas=[]
cantidad= int(input("Cantidad de notas a ingresar: "))
for i in range (cantidad):
    nota= float(input(f"Ingrese Nota {i+1} :"))
    notas.append(nota)
analisis_notas(notas)
    
