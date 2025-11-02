# Función de interpolación de Lagrange
def lagrange(x_points, y_points, x_eval):
    n = len(x_points)
    P = 0  # Polinomio interpolante

    for i in range(n):
        L = 1
        for j in range(n):
            if i != j:  # Evitar el mismo índice
                L *= (x_eval - x_points[j]) / (x_points[i] - x_points[j])
        
        P += y_points[i] * L  # Sumar al polinomio interpolante

    return P

# Ejercicio 1
# Puntos para el primer caso
x_points1 = [1, 4, 6]
y_points1 = [0, 1.386294, 1.791760]
x_eval1 = 2  # Evaluar en x = 2
resultado1 = lagrange(x_points1, y_points1, x_eval1)
print(f"Primer Ejemplo: Interpolación en x = {x_eval1}, es: {resultado1}")

# Ejercicio 2
# Puntos para el segundo caso
x_points2 = [2, 5]
y_points2 = [4, 1]
x_eval2 = 3  # Evaluar en x = 3
resultado2 = lagrange(x_points2, y_points2, x_eval2)
print(f"Segundo Ejemplo: Interpolación en x = {x_eval2}, es: {resultado2}")

# Ejercicio 3
# Puntos para el tercer caso
x_points3 = [2, 2.75, 4]
y_points3 = [1/2, 4/11, 1/4]  # f(x) = 1/x
x_eval3 = 3  # Evaluar en x = 3
resultado3 = lagrange(x_points3, y_points3, x_eval3)
print(f"Tercer Ejemplo: Interpolación en x = {x_eval3}, es: {resultado3}")


# Función de interpolación de Lagrange
def lagrange(x_points, y_points, x_eval):
    n = len(x_points)
    P = 0  # Polinomio interpolante

    for i in range(n):
        L = 1
        for j in range(n):
            if i != j:  # Evitar el mismo índice
                L *= (x_eval - x_points[j]) / (x_points[i] - x_points[j])
        
        P += y_points[i] * L  # Sumar al polinomio interpolante

    return P

# Ejercicio 5.1
# Puntos dados
x_points1 = [0, 1, 3, 6]
y_points1 = [-3, 0, 5, 7]
x_eval1 = 1.8  # Evaluar en x = 1.8

# Calcular el valor interpolado
resultado1 = lagrange(x_points1, y_points1, x_eval1)
print(f"Ejemplo 5.1: Interpolación en x = {x_eval1}, es: {resultado1}")



# Función de interpolación de Lagrange
def lagrange(x_points, y_points, x_eval):
    n = len(x_points)
    P = 0  # Polinomio interpolante

    for i in range(n):
        L = 1
        for j in range(n):
            if i != j:  # Evitar el mismo índice
                L *= (x_eval - x_points[j]) / (x_points[i] - x_points[j])
        
        P += y_points[i] * L  # Sumar al polinomio interpolante

    return P

# Ejemplo 5.1 - Puntos dados y evaluación en x = 1.8
x_points1 = [0, 1, 3, 6]
y_points1 = [-3, 0, 5, 7]
x_eval1 = 1.8  # Evaluar en x = 1.8
resultado1 = lagrange(x_points1, y_points1, x_eval1)
print(f"Ejemplo 5.1: Interpolación en x = {x_eval1}, es: {resultado1}")

# Ejemplo 5.2 (a) - Interpolación con 2 puntos (n = 1)
x_points2a = [1, 5]
y_points2a = [56.5, 113]
x_eval2a = 2
resultado2a = lagrange(x_points2a, y_points2a, x_eval2a)
print(f"Ejemplo 5.2 (a): Interpolación en x = {x_eval2a}, es: {resultado2a}")


