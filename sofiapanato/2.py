sueldo=float(input("Ingrese su sueldo: "))
if sueldo<8000:
    aumento=sueldo*0.12
elif sueldo>=8000:
    aumento=sueldo*0.08
nuevosueldo=aumento+sueldo
print (f"Su nuevo sueldo es:{nuevosueldo}")
print (f"Su aumento es:{aumento}")