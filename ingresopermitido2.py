# Paso 1: Solicitar al usuario que ingrese la edad del cliente


edad = int(input("Por favor ingresa tu edad:  "))


#Paso 2: Verificar si la edad ingresada cumple con el requisito para ingresar a la discoteca

if edad >= 18:
    print("El cliente puede ingresar a la discoteca")
else:
    print("Lo sentimos mucho, no se puede ingresar a la discoteca siendo menor de edad")

