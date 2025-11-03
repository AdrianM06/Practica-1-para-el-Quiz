
def sumatoria(n):
    if n == 1:
        return 1
    return n + sumatoria(n-1)

n = input("Escriba un número entero positivo para sumarlos con sus anteriores:\n--> ")

while int(n)<=0 or not n.isdecimal:
    n = input("Error, por favor, escriba un número entero positivo para sumarlos con sus anteriores\n--> ")

n = int(n)

print(sumatoria(n))
