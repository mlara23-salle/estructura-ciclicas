n = int(input("Digite un numero: "))
suma = 0

for i in range(1, n+1):
    if i % 2 != 0:
        suma = suma + i

print("Resultado:", suma)

n = int(input("Cantidad de datos: "))

suma = 0
cont = 0

# primera pasada
for i in range(n):
    num = int(input("Numero: "))
    suma = suma + num
    cont = cont + 1

prom = suma / cont

# segunda pasada (simulada simple)
suma2 = 0

for i in range(n):
    num = int(input("Numero otra vez: "))
    dif = num - prom
    suma2 = suma2 + (dif * dif)

desv = (suma2 / cont) ** 0.5

print("Desviacion:", desv)

n = int(input("Cantidad de numeros: "))

for i in range(n):
    num = int(input("Numero: "))
    
    cuadrado = num * num
    cubo = num * num * num
    raiz = num ** 0.5

    print("Cuadrado:", cuadrado)
    print("Cubo:", cubo)
    print("Raiz:", raiz)
    
    n = int(input("Cantidad: "))

for i in range(n):
    num = int(input("Numero: "))
    
    if i == 0:
        mayor = num
        menor = num
    else:
        if num > mayor:
            mayor = num
        if num < menor:
            menor = num

suma = mayor + menor

print("Mayor:", mayor)
print("Menor:", menor)
print("Suma:", suma)

n = int(input("Cantidad de ternas: "))
cont = 0

for i in range(n):
    a = int(input("A: "))
    b = int(input("B: "))
    c = int(input("C: "))
    
    if a*a + b*b == c*c:
        cont = cont + 1

print("Total:", cont)

n = int(input("Empleados: "))

for i in range(n):
    hijos = int(input("Hijos: "))
    salario_hora = int(input("Salario hora: "))
    horas = int(input("Horas: "))
    
    salario = salario_hora * horas
    
    if salario < 300000:
        if hijos > 6:
            ret = 0
        else:
            ret = (6 - hijos) / 2
    else:
        if hijos < 3:
            ret = 3
        else:
            ret = 10 / hijos
    
    retencion = salario * (ret / 100)
    subsidio = hijos * 1200
    
    total = salario - retencion + subsidio
    
    print("Total a pagar:", total)
    
    nombre = input("Nombre: ")
tipo = int(input("Tipo: "))
hect = int(input("Hectareas: "))

if tipo == 1:
    costo = hect * 10
elif tipo == 2:
    costo = hect * 15
elif tipo == 3:
    costo = hect * 20
else:
    costo = hect * 30

if hect > 1000:
    costo = costo - (costo * 0.05)

if costo > 3000:
    extra = costo - 3000
    costo = costo - (extra * 0.10)

print("Total:", costo)

suma = 0
mayor = -999
menor = 999

for i in range(30):
    temp = int(input("Temp: "))
    suma = suma + temp
    
    if temp > mayor:
        mayor = temp
    if temp < menor:
        menor = temp

prom = suma / 30

arriba = 0
abajo = 0

for i in range(30):
    temp = int(input("Temp otra vez: "))
    
    if temp > prom:
        arriba = arriba + 1
    else:
        abajo = abajo + 1

print("Promedio:", prom)
print("Arriba:", arriba)
print("Abajo:", abajo)
print("Mayor:", mayor)
print("Menor:", menor)

num = int(input("Numero: "))
base = int(input("Base: "))

resultado = ""

while num > 0:
    residuo = num % base
    resultado = str(residuo) + resultado
    num = num // base

print("Resultado:", resultado)

m = int(input("Numero: "))

cont = 0
suma = 0

for i in range(2, m+1):
    primo = 1
    
    for j in range(2, i):
        if i % j == 0:
            primo = 0
    
    if primo == 1:
        print(i)
        cont = cont + 1
        suma = suma + i

print("Cantidad:", cont)
print("Suma:", suma)

n = int(input("Estudiantes: "))

suma = 0
ap = 0
rep = 0

for i in range(n):
    nota = int(input("Nota: "))
    suma = suma + nota
    
    if i == 0:
        mayor = nota
        menor = nota
    else:
        if nota > mayor:
            mayor = nota
        if nota < menor:
            menor = nota
    
    if nota >= 60:
        ap = ap + 1
    else:
        rep = rep + 1

prom = suma / n

print("Promedio:", prom)
print("Aprobados:", ap)
print("Reprobados:", rep)
print("Mayor:", mayor)
print("Menor:", menor)

