n=int(input("ingrese el valor de n: "))
serie=0
for i in range(1,n+1):
    serie=serie+(i**i)
print("la suma de los numeros es: ",serie)