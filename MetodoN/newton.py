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
