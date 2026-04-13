#1.Basico
for i in range(101):
    print(i)

#2.Multiples de 2
for i in range (2,501,2):
    print (i)

#3.Contando Vanilla Ice
for i in range (1, 101):
    if i%10==0:
        print("baby")
    elif i%5==0:
        print("ice ice")
    else:
        print(i)

#4.Wow. Número gigante a la vista
a=0
for i in range (0,500001,2):
    a+=i
print (a)

#5.Regrésame al 3
for i in range (2024,0,-3):
    print (i)

#6.Contador dinámico
numInicial=0
numFinal=50  
multiplo=5

for i in range (numInicial,numFinal+1):
    if i % multiplo == 0:
        print (i)


