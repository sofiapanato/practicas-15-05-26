nivel=int(input("Ingrese su nivel en la empresa: "))
sueldo=float(input("Ingrese su sueldo: "))
if nivel==1:
    nuevosueldo=sueldo+sueldo*0.12
elif nivel==2:
    nuevosueldo=sueldo+sueldo*0.08
elif nivel==3:
    nuevosueldo=sueldo+sueldo*0.05
elif nivel==4:
    nuevosueldo=sueldo+sueldo*0.038
else:
    nuevosueldo=sueldo
print("su nivel es: ",nivel)
print("su sueldo anterior es: ",sueldo)
print("su nuevo sueldo es: ",nuevosueldo)