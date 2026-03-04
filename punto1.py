total = 0
opcion = 1
cantidad=0

while opcion != 0:
    print(" TIENDA DON PEPE ")
    print("1. Agregar artículo")
    print("0. Finalizar compra")
    
    opcion = int(input("Seleccione una opción: "))

    if opcion == 1:
        valor = float(input("Ingrese el valor del artículo: "))
        cantidad= int(input('ingrese la cantidad'))
        if valor < 0:
            print("Valor incorrecto. Ingrese un valor positivo.")
        else:
            total = total + valor
            total = total * valor 
            print("Artículo agregado.")

    elif opcion == 0:
        print("Finalizando compra")

    else:
        print("Opción no válida.")

print(" RESUMEN ")
print("Total sin descuento: ", total)
print ('cantidad total: ', cantidad)


if total > 10000:
    descuento = total * 0.10
    total_pagar = total - descuento
    print("Descuento aplicado (10%): ", descuento)
else:
    total_pagar = total

print("Total a pagar: ", total_pagar)
print ("cantida de articulos: ", cantidad)
print("Gracias por su compra")


