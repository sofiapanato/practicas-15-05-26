a=int(input("ingrese el primer dato:  "))
print(a)
b=int(input("ingrese el segudo dato:  "))
print(b)
c=int(input("ingrese el tercer dato:  "))
print(c)
if a > b and b > c:
    print(c, b, a)
elif a < c and c > b:
    print(b, c, a)
elif b > c and b > a:
    print(a, c, b)
elif b < a and a > c:
    print(c, a, b)
elif c > a and a > b:
    print(b, a, c)
elif c > b and b > a:
    print(a, b, c)
