def calculo_promedio():
    notas=[]
    for i in range(total_Notas):
        nota= int(input(f"Ingrese notas {i+1} "))
        notas.append(nota)
    promedio= sum(notas)/total_Notas
    print (f"Tu promedio es {promedio}")

total_Notas= int(input ("Ingrese Cantidad de notas a promediar :"))
calculo_promedio()

