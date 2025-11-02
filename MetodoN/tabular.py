import numpy as np

# Interpolación de Lagrange (en todos los ejercicios)
def lagrange(x_points, y_points, x_eval):
    n = len(x_points)
    P = 0
    for i in range(n):
        L = 1
        for j in range(n):
            if i != j:
                L *= (x_eval - x_points[j]) / (x_points[i] - x_points[j])
        P += y_points[i] * L
    return P

# Ejemplo 1: Interpolación Lagrange en x = 2
x_points_1 = [1, 4, 6]
y_points_1 = [0, 1.386294, 1.791760]
x_eval_1 = 2
result_1 = lagrange(x_points_1, y_points_1, x_eval_1)
print(f"Primer Ejemplo: Interpolación en x = {x_eval_1}, es: {result_1}")

# Ejemplo 2: Interpolación Lagrange en x = 3
x_points_2 = [2, 3]
y_points_2 = [4, 9]
x_eval_2 = 3
result_2 = lagrange(x_points_2, y_points_2, x_eval_2)
print(f"Segundo Ejemplo: Interpolación en x = {x_eval_2}, es: {result_2}")

# Ejemplo 3: Interpolación Lagrange en x = 3
x_points_3 = [1, 2, 3]
y_points_3 = [1, 4, 9]
x_eval_3 = 3
result_3 = lagrange(x_points_3, y_points_3, x_eval_3)
print(f"Tercer Ejemplo: Interpolación en x = {x_eval_3}, es: {result_3}")

# Ejemplo 5.1: Interpolación en x = 1.8 (con los puntos dados)
x_points_5_1 = [0, 1, 3, 6]
y_points_5_1 = [-3, 0, 5, 7]
x_eval_5_1 = 1.8
result_5_1 = lagrange(x_points_5_1, y_points_5_1, x_eval_5_1)
print(f"Ejemplo 5.1: Interpolación en x = {x_eval_5_1}, es: {result_5_1}")

# Ejemplo 5.2: Interpolación con dos puntos para x = 2
x_points_5_2_a = [1, 5]
y_points_5_2_a = [56.5, 113]
x_eval_5_2_a = 2
result_5_2_a = lagrange(x_points_5_2_a, y_points_5_2_a, x_eval_5_2_a)
print(f"Ejemplo 5.2 (a): Interpolación en x = {x_eval_5_2_a}, es: {result_5_2_a}")

# Ejemplo 5.2: Interpolación con tres puntos para x = 2
x_points_5_2_b = [5, 20, 40]
y_points_5_2_b = [56.5, 113, 181]
x_eval_5_2_b = 25
result_5_2_b = lagrange(x_points_5_2_b, y_points_5_2_b, x_eval_5_2_b)
print(f"Ejemplo 5.2 (b): Interpolación en x = {x_eval_5_2_b}, es: {result_5_2_b}")

# Ejemplo 5.2: Interpolación con cuatro puntos para x = 2
x_points_5_2_c = [5, 20, 40, 100]
y_points_5_2_c = [56.5, 113, 181, 214.5]
x_eval_5_2_c = 2
result_5_2_c = lagrange(x_points_5_2_c, y_points_5_2_c, x_eval_5_2_c)
print(f"Ejemplo 5.2 (c): Interpolación en x = {x_eval_5_2_c}, es: {result_5_2_c}")

# Diferencias Divididas de Newton (para la tabla de diferencias divididas)
def diferencias_divididas(x, f):
    n = len(x)
    tabla = np.zeros((n, n))
    tabla[:, 0] = f

    # Calcular diferencias divididas
    for j in range(1, n):
        for i in range(n-j):
            tabla[i, j] = (tabla[i+1, j-1] - tabla[i, j-1]) / (x[i+j] - x[i])
    return tabla

# Ejemplo de diferencias divididas con la tabla
x_vals = [1.0, 1.3, 1.6, 1.9, 2.2]
f_vals = [0.7651977, 0.6200860, 0.4554022, 0.2818186, 0.1103623]
tabla_dd = diferencias_divididas(x_vals, f_vals)

print("Tabla de Diferencias Divididas:")
print(tabla_dd)

# Polinomio de Newton (forma dividida hacia adelante)
def newton_polynomial(x_vals, tabla_dd, x):
    n = len(x_vals)
    result = tabla_dd[0, 0]
    product = 1
    for i in range(1, n):
        product *= (x - x_vals[i-1])
        result += tabla_dd[0, i] * product
    return result

# Evaluar P4(x) en un valor específico
x_eval_newton = 1.5
result_newton = newton_polynomial(x_vals, tabla_dd, x_eval_newton)
print(f"Evaluación de P4(1.5) = {result_newton}")






def newton_divided_diff(x_points, y_points, x_eval):
    """
    Interpolación por diferencias divididas de Newton
    """
    n = len(x_points)
    # Construir tabla de diferencias divididas
    coef = [y for y in y_points]
    for j in range(1, n):
        for i in range(n-1, j-1, -1):
            coef[i] = (coef[i] - coef[i-1]) / (x_points[i] - x_points[i-j])
    
    # Evaluar el polinomio de Newton en x_eval
    P = coef[-1]
    for i in range(n-2, -1, -1):
        P = P * (x_eval - x_points[i]) + coef[i]
    
    return P


# Datos de ejemplo (tabulados)
x_points = [1, 5, 20, 40]  # Valores de x
y_points = [56.5, 113, 181, 214.5]  # Valores de f(x) = x^2
x_eval = 2 # Punto donde interpolamos

resultado = newton_divided_diff(x_points, y_points, x_eval)
print(f"Interpolación en x = {x_eval}, es: {resultado}")
