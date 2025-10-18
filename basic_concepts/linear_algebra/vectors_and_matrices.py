import numpy as np

# --- 1. Representación de un Vector (un solo dato/cliente) ---
# Un vector de 3 dimensiones (3 características)
cliente_A = np.array([35, 2, 50000])

print("Vector (Cliente A):")
print(cliente_A)
print("Forma (Shape):", cliente_A.shape)
# (3,) significa 3 elementos, 1 dimensión.

print("-" * 20)

# --- 2. Representación de una Matriz (el conjunto de datos) ---
# Cada fila es un cliente (un vector), las columnas son las características.
datos_clientes = np.array([
    [35, 2, 50000],   # Cliente A
    [22, 5, 30000],   # Cliente B
    [48, 1, 90000]    # Cliente C
])

print("Matriz (Datos de Clientes):")
print(datos_clientes)
print("Forma (Shape):", datos_clientes.shape)
# (3, 3) significa 3 filas y 3 columnas.

# tarea: Basado en el ejemplo anterior, usa la matriz datos_clientes

# Extraer el vector de datos del Cliente B (la segunda fila).
cliente_B_shape = datos_clientes[1]
cliente_B_shape_array = np.array([cliente_B_shape])
print("Vector (Cliente B):")
print(cliente_B_shape)
print("Forma (Shape):", cliente_B_shape.shape)
# (3,) significa 1 fila y 3 columnas.
print("Vector (Cliente B): array")
print(cliente_B_shape_array)
print("Forma (Shape):", cliente_B_shape_array.shape)
# (1, 3) significa 1 fila y 3 columnas.

# Aplicar la operación de transposición a este vector del Cliente B 
# usando el método .T o .reshape(), para convertirlo de un vector fila
# a un vector columna, y luego imprimir la nueva forma.
cliente_B_shape_array_transposed = cliente_B_shape_array.T
print("Vector (Cliente B): transposed array")
print(cliente_B_shape_array_transposed)
print("Forma (Shape):", cliente_B_shape_array_transposed.shape)
# (3, 1) significa 3 filas y 1 columna.

print("-" * 60)
print()

# --- 3. Multiplicación Matricial: Simulando una Red Neuronal ---
# Matriz de Pesos (W) de la red neuronal: 4 filas (salidas) x 3 columnas (entradas)
# Estos pesos W son los que la red "aprende" durante el entrenamiento.
W = np.array([
    [0.1, 0.5, 0.2],
    [0.9, 0.0, 0.4],
    [0.3, 0.8, 0.7],
    [0.6, 0.1, 0.5]
])  # (4, 3)

# Vector de Entrada (x) del Cliente B (forma (3, 1) - vector columna)
# Edad, Compras, Ingreso
x = np.array([22, 5, 30000]).reshape(3, 1)

# Multiplicación Matricial: np.dot() o el operador @ (a partir de Python 3.5)
# Esto simula el paso de los datos a través de la capa.
activaciones_z = W @ x

print("=== MULTIPLICACIÓN MATRICIAL EN REDES NEURONALES ===")
print("Matriz de Pesos (W) - Forma:", W.shape)
print("Vector de Entrada (x) - Forma:", x.shape)
print("-" * 50)
print("Vector de Activaciones (z) - Resultado de W @ x:")
print(activaciones_z)
print("Forma del Resultado:", activaciones_z.shape)
print("=" * 50)


print()
print("-" * 60)
print()

# --- 4. ✍️ Actividad Práctica: Cálculo Manual ---
# tarea: Calcula a mano (o con tu calculadora) el valor del segundo elemento 
# del vector de salida z (es decir, z[1]).
# 
# Pista: El elemento z[i] es el resultado del producto punto (dot product)
# entre la fila i de W y el vector x.
#
# Fórmula: z[1] = W[1,0] * x[0] + W[1,1] * x[1] + W[1,2] * x[2]
#          z[1] = 0.9 * 22 + 0.0 * 5 + 0.4 * 30000 = ?
#
# ¿Cuál es tu resultado? Compáralo con el valor calculado arriba.

# Matriz de Pesos (W) - Repitiendo para la tarea
W = np.array([
    [0.1, 0.5, 0.2],  # Fila 0
    [0.9, 0.0, 0.4],  # Fila 1
    [0.3, 0.8, 0.7],  # Fila 2
    [0.6, 0.1, 0.5]   # Fila 3
])

# Vector de Entrada (x) del Cliente B
x = np.array([22, 5, 30000]).reshape(3, 1)  # (3, 1)

print()
print("-" * 60)
print()

# --- 5. Eigenvalores y Eigenvectores: Análisis Avanzado ---
# tarea: Dada la matriz A (que podría representar una matriz de covarianza),
# analiza los eigenvalores y eigenvectores calculados por NumPy.
# 
# Preguntas para reflexionar:
# 1. ¿Qué significan los eigenvalores obtenidos?
# 2. ¿Cuál eigenvalor es mayor y por qué importa?
# 3. ¿Cómo se relaciona esto con PCA (Principal Component Analysis)?

# Matriz A de ejemplo (podría ser una matriz de covarianza simplificada)
A = np.array([
    [1, 2],
    [2, 4]
])

# NumPy calcula los valores y vectores propios de la matriz A
# 'eigvals' es lambda (los valores propios / eigenvalues)
# 'eigvecs' es v (los vectores propios / eigenvectors)
eigvals, eigvecs = np.linalg.eig(A)

print("=== EIGENVALORES Y EIGENVECTORES ===")
print("Matriz A:")
print(A)
print("-" * 50)
print("Valores Propios (λ - lambda):", eigvals)
print("\nVectores Propios (v):")
print(eigvecs)
print("=" * 50)
print()
print("✅ ¡Felicidades! Has completado el módulo de Vectores y Matrices.")
print("📚 Revisa el README.md para ejercicios adicionales.")
