# Álgebra Lineal para Machine Learning

## 📚 Introducción

El álgebra lineal es la base matemática fundamental del Machine Learning y Deep Learning. Los datos se representan como vectores y matrices, y todas las operaciones en redes neuronales son fundamentalmente operaciones de álgebra lineal.

## 🎯 Objetivos de Aprendizaje

- Comprender la diferencia entre vectores 1D, vectores fila y vectores columna
- Dominar las operaciones básicas con matrices en NumPy
- Entender la importancia de las formas (shapes) en ML
- Aplicar transposiciones y reshaping de datos

## 📖 Contenido

### 1. Vectores y Matrices (`vectors_and_matrices.py`)

Este módulo cubre los conceptos fundamentales de representación de datos en NumPy.

#### Conceptos Clave

**Vector**: Un arreglo unidimensional de números. En ML, representa un punto de datos individual con múltiples características.

**Matriz**: Un arreglo bidimensional de números. En ML, representa un conjunto de datos donde cada fila es una observación y cada columna es una característica.

## 📊 Guía de Referencia Rápida: Formas de Vectores en NumPy

| Variable | Tipo de Objeto | Forma (Shape) | Concepto de Álgebra Lineal | Uso Práctico en ML |
|----------|---------------|---------------|---------------------------|-------------------|
| `cliente_B_shape` | Vector 1D | `(3,)` | Vector (matriz de rango 1). No tiene una orientación definida (fila o columna). | Representación compacta de un solo punto de datos. NumPy puede tratarlo como fila o columna según el contexto. |
| `cliente_B_shape_array` | Matriz 2D | `(1, 3)` | Vector Fila (1 fila, 3 columnas). | Se usa cuando necesitas que el vector actúe explícitamente como una fila en operaciones matriciales. |
| `cliente_B_shape_array_transposed` | Matriz 2D | `(3, 1)` | Vector Columna (3 filas, 1 columna). | La forma estándar para representar un vector en álgebra lineal. Crucial para la multiplicación matricial, ya que esta es la orientación requerida para aplicar pesos en las redes neuronales. |

### 🔍 ¿Por Qué Importan las Formas?

En Machine Learning y Deep Learning, las formas de los arrays son críticas:

1. **Multiplicación Matricial**: Para multiplicar matrices A × B, el número de columnas de A debe coincidir con el número de filas de B.

2. **Redes Neuronales**: Los pesos de una capa densa tienen forma `(input_features, output_features)`, y los datos de entrada deben ser `(batch_size, input_features)`.

3. **Broadcasting**: NumPy puede realizar operaciones entre arrays de diferentes formas bajo ciertas reglas, pero debes entender las formas para evitar errores.

## 💻 Ejemplos de Uso

### Crear un Vector
```python
import numpy as np

# Vector 1D (más común para un solo dato)
cliente = np.array([35, 2, 50000])
print(cliente.shape)  # (3,)
```

### Crear una Matriz
```python
# Matriz 2D (conjunto de datos)
datos = np.array([
    [35, 2, 50000],   # Cliente 1
    [22, 5, 30000],   # Cliente 2
    [48, 1, 90000]    # Cliente 3
])
print(datos.shape)  # (3, 3)
```

### Convertir Vector a Vector Fila
```python
cliente = np.array([35, 2, 50000])
cliente_fila = np.array([cliente])
# o también: cliente_fila = cliente.reshape(1, -1)
print(cliente_fila.shape)  # (1, 3)
```

### Convertir Vector a Vector Columna
```python
cliente = np.array([35, 2, 50000])
cliente_columna = cliente.reshape(-1, 1)
# o también: cliente_columna = cliente[:, np.newaxis]
print(cliente_columna.shape)  # (3, 1)
```

### Transposición
```python
# Transponer convierte filas en columnas y viceversa
matriz = np.array([[1, 2, 3],
                   [4, 5, 6]])
print(matriz.shape)      # (2, 3)
print(matriz.T.shape)    # (3, 2)
```

## 🎯 Ejercicios

1. Ejecuta `vectors_and_matrices.py` y observa las diferentes formas
2. Modifica el código para crear una matriz de 5 clientes con 4 características cada uno
3. Practica la extracción de filas, columnas y elementos individuales
4. Experimenta con diferentes métodos de reshape y transposición

## 🔜 Próximos Pasos

Una vez que domines estos conceptos, estarás listo para:
- Operaciones matriciales (suma, multiplicación)
- Producto punto (dot product)
- Normas de vectores
- Matrices identidad y diagonales
- Inversas de matrices
- Eigenvalores y eigenvectores

## 📚 Recursos Adicionales

- [NumPy Documentation - Array Shapes](https://numpy.org/doc/stable/user/basics.broadcasting.html)
- [3Blue1Brown - Essence of Linear Algebra](https://www.youtube.com/playlist?list=PLZHQObOWTQDPD3MizzM2xVFitgF8hE_ab)
- [MIT OpenCourseWare - Linear Algebra](https://ocw.mit.edu/courses/mathematics/18-06-linear-algebra-spring-2010/)

---

**¡Sigue practicando! El álgebra lineal es la base de todo en AI. 🚀**

