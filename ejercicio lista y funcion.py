def promedio_ventas(ventas):
    promedio=sum(ventas)/len(ventas)
    print (f"El Promedio de ventas es : {promedio:.2f}")

ventas=[]
for i in range (7):
    monto=float(input (f"Ingrese ventas del dia {i+1} : "))
    ventas.append(monto)

promedio_ventas(ventas)





