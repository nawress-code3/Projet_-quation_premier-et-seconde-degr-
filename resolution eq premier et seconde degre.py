import math
print("1. Premier degre")
print("2. Seconde degre")
choix=input("choisir 1 ou 2 :")
if choix == "1":
    a=float(input("a = "))
    b=float(input("b = "))
    if a!=0:
        print("x = ",-b/a)
    elif b==0:
        print("Infinite de solution")
    else:
        print("Auccune solution")
elif choix == "2":
    a=float(input("a = "))
    b=float(input("b = "))
    c=float(input("c = "))
    if a==0:
        print(" a doit etre different de 0")
    else:
        d = b**2 - 4*a*c
        print("Delta =",d)
        if d>0:
            print("x1=",-b-math.sqrt(d)/(2*a))
            print("x2=",-b+math.sqrt(d)/(2*a))
        elif d==0:
            print("x =",-b/(2*a))
        else:
            print("Auccune solution reelle")
else:
    print("choix invalidei")                
