for i in range(10): #So um valor ele automaticamente é parametro fim
    print("Hello world")

for i in range(2,10): #Se tem dois valores eles serão (parametro inicio, parametro fim)
    print("Hello world")

for i in range(2,10,2): #Se tem três valores eles serão (parametro inicio, parametro fim, controlador de passos)
    print("Hello world")

for i in range(10):
    if i == 5:
        break
    print(i)

for i in range (10):
    if i ==2:
        continue
    print(i)