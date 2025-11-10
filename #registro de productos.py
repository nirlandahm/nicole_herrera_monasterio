#registro de productos

def mostrar_stock (productos):
    print ("Stock actual : ")
    for producto in productos: 
        print (f"-{producto}")

def agregar_producto(productos):
    nuevo= input("Ingrese nombre de producto a agregar :") 
    productos.append(nuevo)   

productos=[]

print ("1. Agregar producto")
print ("2. Mostrar productos")
menu=int(input ("Ingrese opcion (numero) : "))

if menu==1: 
    cantidad=int(input(f"Cantidad de productos a agrega :"))
    for i in range (cantidad): 
        print (f"Producto {i+1} :")
        agregar_producto(productos)
elif menu ==2:
    mostrar_stock(productos)
     
