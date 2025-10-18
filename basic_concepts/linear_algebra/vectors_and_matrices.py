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

# Aplicar la operación de transposición a este vector del Cliente B usando el método .T o .reshape(), para convertirlo de un vector fila a un vector columna, y luego imprimir la nueva forma.
cliente_B_shape_array_transposed = cliente_B_shape_array.T
print("Vector (Cliente B): transposed array")
print(cliente_B_shape_array_transposed)
print("Forma (Shape):", cliente_B_shape_array_transposed.shape)
# (3, 1) significa 3 filas y 1 columna.