n=int(input("Ingrese la cantidad de numeros a procesar: "))
sumapares=0
sumaimpares=0
cuentaimpares=0
for i in range(1,n+1):
    numero=int(input("Ingrese el numero: "))
    if numero%2==0:
        sumapares=sumapares+numero
    else:
        sumaimpares=sumaimpares+numero
        cuentaimpares=cuentaimpares+1
print("La suma de los numeros pares es: ",sumapares)
if cuentaimpares>0:
    promedio=sumaimpares/cuentaimpares
    print("El promedio de los numeros impares es: ",promedio)
else:
    print("No se ingresaron numeros impares")