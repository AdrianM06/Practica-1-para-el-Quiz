
def fibonacci_con_memo(n, memo):
    if n == memo.key:
        return memo.value
    else:
        return memo[n] = (fibonacci_recursivo(n-1) + fibonacci_recursivo(n-2))


n = int(input("Escribe un número entero positivo:\n--> "))
memo = {0: 0, 1: 1}

print(fibonacci_con_memo(n, memo))