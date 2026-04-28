#Definir funcion para calcular el precio con un descuento
def calcular_precio_final(precio, descuento):

    if descuento < 1 and descuento > 100:
        print("Error: El descuento no es real (1% - 100%)")

    precioFinal = precio * (1 + (descuento / 100))

    return print("El precio final del articulo es de: ", precioFinal)


