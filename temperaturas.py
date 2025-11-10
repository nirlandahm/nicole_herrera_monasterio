
temperaturas=[]
Cantidad_temperatura=int(input("Numeros de dias a ingresar :"))
for i in range (Cantidad_temperatura):
    temperatura=float(input(f"Ingrese dato {i+1} :"))
    temperaturas.append(temperatura)
promedio=sum(temperaturas)/Cantidad_temperatura
print (max(temperaturas))
print (min(temperaturas)) 
print (promedio)   
     

