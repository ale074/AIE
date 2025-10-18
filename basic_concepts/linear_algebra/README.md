# Álgebra Lineal para Machine Learning

## 📚 Introducción

El álgebra lineal es la base matemática fundamental del Machine Learning y Deep Learning. Los datos se representan como vectores y matrices, y todas las operaciones en redes neuronales son fundamentalmente operaciones de álgebra lineal.

> **"Sin álgebra lineal, no hay Deep Learning"** - Todo modelo de ML, desde regresión lineal hasta transformers, se basa en operaciones matriciales.

## 🎯 Objetivos de Aprendizaje

Al completar este módulo, podrás:

- ✅ Comprender la diferencia entre vectores 1D, vectores fila y vectores columna
- ✅ Dominar las operaciones básicas con matrices en NumPy
- ✅ Entender la importancia de las formas (shapes) en ML
- ✅ Aplicar transposiciones y reshaping de datos
- ✅ Realizar multiplicación matricial para simular redes neuronales
- ✅ Calcular eigenvalores y eigenvectores para análisis de datos
- ✅ Aplicar estos conceptos en problemas reales de ML

## 📖 Contenido del Módulo

### 1. Vectores y Matrices (`vectors_and_matrices.py`)

Este módulo progresivo te lleva desde los fundamentos hasta aplicaciones prácticas en redes neuronales.

#### 📦 Parte 1: Fundamentos

**Vector**: Un arreglo unidimensional de números. En ML, representa un punto de datos individual con múltiples características.

```python
# Ejemplo: Cliente con [edad, compras, ingreso]
cliente = np.array([35, 2, 50000])
```

**Matriz**: Un arreglo bidimensional de números. En ML, representa un conjunto de datos donde cada fila es una observación y cada columna es una característica.

```python
# Ejemplo: Dataset de clientes
datos = np.array([
    [35, 2, 50000],  # Cliente A
    [22, 5, 30000],  # Cliente B  
    [48, 1, 90000]   # Cliente C
])
```

#### 🔄 Parte 2: Formas y Transformaciones

Aprenderás las diferencias críticas entre:
- **Vector 1D** `(3,)`: Representación compacta
- **Vector Fila** `(1, 3)`: Para operaciones matriciales específicas
- **Vector Columna** `(3, 1)`: Forma estándar en álgebra lineal y DL
- **Transposición**: Convertir entre filas y columnas

#### 🧠 Parte 3: Multiplicación Matricial en Redes Neuronales

Simularás el funcionamiento de una capa de red neuronal:

```python
W @ x = z
```

Donde:
- **W** `(4, 3)`: Matriz de pesos (lo que la red "aprende")
- **x** `(3, 1)`: Vector de entrada (datos del cliente)
- **z** `(4, 1)`: Vector de activaciones (salida de la capa)

Esta es la operación fundamental en **todas** las redes neuronales.

#### 🎯 Parte 4: Eigenvalores y Eigenvectores

Conceptos avanzados usados en:
- **PCA** (Principal Component Analysis): Reducción de dimensionalidad
- **Estabilidad de redes**: Análisis de convergencia
- **Análisis de covarianza**: Entender relaciones en datos

```python
A @ v = λ * v
```

Donde:
- **A**: Matriz a analizar
- **v**: Eigenvector (dirección especial)
- **λ** (lambda): Eigenvalor (factor de escala)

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

## 🚀 Cómo Usar Este Módulo

### Ejecución del Script

```bash
# Desde el directorio del módulo
cd basic_concepts/linear_algebra
python3 vectors_and_matrices.py
```

### Flujo de Aprendizaje Recomendado

1. **Lee este README completo** (10 min)
2. **Ejecuta el script** y observa los outputs (5 min)
3. **Lee el código línea por línea** con los comentarios (15 min)
4. **Completa los ejercicios** marcados con `# tarea:` (20-30 min)
5. **Experimenta** modificando valores y probando (10 min)

## 🎯 Ejercicios y Tareas

El archivo `vectors_and_matrices.py` contiene **3 tareas prácticas**:

### 📝 Tarea 1: Extracción y Transformación de Vectores
**Línea ~27-46**

Trabajarás con:
- Extracción de una fila de una matriz (Cliente B)
- Conversión entre diferentes formas de vectores
- Aplicación de transposición

**Objetivo**: Dominar la manipulación de formas, crítico para operaciones de ML.

### 📝 Tarea 2: Cálculo Manual de Multiplicación Matricial
**Línea ~76-86**

Deberás:
- Calcular manualmente el segundo elemento de la salida `z[1]`
- Usar producto punto entre una fila de W y el vector x
- Verificar tu resultado con el output del código

**Objetivo**: Entender qué hace realmente una red neuronal "por dentro".

**Fórmula**: 
```
z[1] = W[1,0] * x[0] + W[1,1] * x[1] + W[1,2] * x[2]
z[1] = 0.9 * 22 + 0.0 * 5 + 0.4 * 30000 = ?
```

### 📝 Tarea 3: Interpretación de Eigenvalores
**Línea ~88-104**

Analiza:
- Los eigenvalores calculados por NumPy
- Los eigenvectores correspondientes
- Qué significan para la matriz A

**Objetivo**: Prepararte para PCA y análisis de componentes principales.

### 💪 Ejercicios Adicionales (Opcional)

1. **Ejercicio de Expansión**
   - Modifica el código para crear una matriz de 5 clientes con 4 características
   - Ajusta la matriz de pesos W para que tenga dimensiones compatibles
   - Recalcula las activaciones

2. **Ejercicio de Broadcasting**
   - Crea un vector de bias `b` de forma `(4, 1)`
   - Suma el bias a las activaciones: `z = W @ x + b`
   - Observa cómo NumPy maneja la suma automáticamente

3. **Ejercicio de Batch Processing**
   - Convierte la matriz `datos_clientes` a forma `(3, 3)` donde cada fila es un cliente
   - Realiza `W @ datos_clientes.T` para procesar todos los clientes a la vez
   - Compara con procesar cada cliente individualmente

4. **Ejercicio de Normalización**
   - Normaliza los datos de clientes (media 0, desviación estándar 1)
   - Usa: `(x - x.mean()) / x.std()`
   - Observa cómo cambian las activaciones

## 🔜 Próximos Pasos

Una vez que domines estos conceptos, estarás listo para:

### Nivel Intermedio
- ✏️ Operaciones matriciales avanzadas (suma, multiplicación elemento a elemento)
- ✏️ Producto punto (dot product) y producto de Kronecker
- ✏️ Normas de vectores (L1, L2, infinito)
- ✏️ Matrices especiales (identidad, diagonales, triangulares)

### Nivel Avanzado
- 🎓 Inversas de matrices y pseudo-inversas
- 🎓 Descomposición de matrices (LU, QR, SVD)
- 🎓 Espacios vectoriales y transformaciones lineales
- 🎓 Optimización convexa para ML

### Aplicaciones en ML
- 🤖 Regresión lineal desde álgebra lineal
- 🤖 PCA (Principal Component Analysis)
- 🤖 Regularización (Ridge, Lasso) con álgebra
- 🤖 Backpropagation como operaciones matriciales

## ❓ Preguntas Frecuentes

### ¿Por qué importa tanto la forma (shape)?

En Deep Learning, los errores de forma son los más comunes. Una forma incorrecta puede:
- Causar errores en tiempo de ejecución
- Producir resultados incorrectos silenciosamente (con broadcasting)
- Hacer que tu modelo no entrene correctamente

**Regla de oro**: Siempre verifica las formas antes de operaciones matriciales.

### ¿Cuándo usar (n,) vs (n,1) vs (1,n)?

- **`(n,)`**: Vector 1D de NumPy, flexible pero puede causar confusión
- **`(n,1)`**: Vector columna, **preferido en ML/DL** (forma estándar matemática)
- **`(1,n)`**: Vector fila, usado en casos específicos

**Recomendación**: Usa siempre `(n,1)` para vectores en ML para evitar ambigüedad.

### ¿Qué es @ vs * vs np.dot()?

- **`@`**: Multiplicación matricial (producto punto) - **Preferido en Python 3.5+**
- **`*`**: Multiplicación elemento a elemento (Hadamard product)
- **`np.dot()`**: Producto punto (legacy, usa `@` en su lugar)

```python
A = np.array([[1, 2], [3, 4]])
B = np.array([[5, 6], [7, 8]])

A @ B    # Multiplicación matricial: [[19, 22], [43, 50]]
A * B    # Elemento a elemento:      [[5, 12], [21, 32]]
```

### ¿Cómo se relaciona esto con TensorFlow/PyTorch?

Todo lo que aprendes aquí se aplica directamente:

**NumPy** → **TensorFlow** → **PyTorch**
- `np.array` → `tf.Tensor` → `torch.Tensor`
- `@` → `tf.matmul` / `@` → `torch.matmul` / `@`
- `.T` → `.T` → `.T`
- `reshape` → `tf.reshape` → `.reshape`

**Los conceptos son idénticos**, solo cambia la API.

### ¿Por qué eigenvalores en ML?

Los eigenvalores aparecen en:
1. **PCA**: Eigenvalores de la matriz de covarianza indican varianza explicada
2. **Convergencia**: Eigenvalores de la matriz Hessiana determinan estabilidad del entrenamiento
3. **Graph Neural Networks**: Eigenvalores del grafo de adyacencia
4. **Análisis de redes**: Detectar comunidades y estructuras

## 🎨 Principios de Código Aplicados

Este módulo sigue los estándares establecidos en [`CODING_STANDARDS.md`](../../CODING_STANDARDS.md):

### Clean Code
- ✅ **Nombres descriptivos**: `cliente_B_shape_array_transposed` describe exactamente qué es
- ✅ **Comentarios explicativos**: Cada sección tiene su propósito documentado
- ✅ **Progresión lógica**: De simple a complejo, construyendo sobre conceptos previos

### Código Educativo
- ✅ **Claridad sobre eficiencia**: El código prioriza el entendimiento
- ✅ **Ejemplos contextualizados**: Datos de clientes reales, no arrays abstractos
- ✅ **Conexión con ML**: Cada concepto se relaciona con aplicaciones prácticas

### Estructura
- ✅ **Separación de conceptos**: Cada parte del script tiene un propósito único
- ✅ **Tareas progresivas**: De observación a cálculo manual a análisis

## 📚 Recursos Adicionales

### Documentación Oficial
- [NumPy Documentation - Array Shapes](https://numpy.org/doc/stable/user/basics.broadcasting.html)
- [NumPy Linear Algebra](https://numpy.org/doc/stable/reference/routines.linalg.html)
- [Broadcasting in NumPy](https://numpy.org/doc/stable/user/basics.broadcasting.html)

### Tutoriales Visuales
- [3Blue1Brown - Essence of Linear Algebra](https://www.youtube.com/playlist?list=PLZHQObOWTQDPD3MizzM2xVFitgF8hE_ab) ⭐ **Altamente recomendado**
- [Khan Academy - Linear Algebra](https://www.khanacademy.org/math/linear-algebra)

### Cursos Universitarios
- [MIT 18.06 - Linear Algebra](https://ocw.mit.edu/courses/mathematics/18-06-linear-algebra-spring-2010/) - Gilbert Strang
- [Stanford CS229 - Linear Algebra Review](http://cs229.stanford.edu/section/cs229-linalg.pdf)

### Libros
- **"Linear Algebra and Its Applications"** - Gilbert Strang
- **"Introduction to Linear Algebra"** - Gilbert Strang
- **"Deep Learning"** - Goodfellow et al. (Capítulo 2: Linear Algebra)

### Práctica Interactiva
- [Immersive Linear Algebra](http://immersivemath.com/ila/index.html) - Libro interactivo
- [Matrix Calculus](http://www.matrixcalculus.org/) - Calculadora de derivadas matriciales

## 🎯 Checklist de Dominio

Antes de pasar al siguiente módulo, deberías poder:

- [ ] Crear vectores y matrices en NumPy sin consultar documentación
- [ ] Explicar la diferencia entre `(n,)`, `(n,1)` y `(1,n)`
- [ ] Realizar transposición y reshape con confianza
- [ ] Calcular manualmente el resultado de una multiplicación matricial pequeña
- [ ] Entender por qué `W @ x` requiere que las formas sean compatibles
- [ ] Interpretar el significado de eigenvalores en contexto de ML
- [ ] Aplicar estos conceptos a un problema real de datos

## 💬 Notas del Instructor

> **Tip de Aprendizaje**: No te preocupes si los eigenvalores parecen abstractos al principio. Su verdadera utilidad se vuelve clara cuando llegues a PCA y reducción de dimensionalidad. Por ahora, enfócate en dominar las operaciones matriciales básicas.

> **Error Común**: Muchos principiantes asumen que NumPy "arreglará" automáticamente las formas con broadcasting. Esto puede funcionar pero también causar bugs silenciosos. Siempre sé explícito con las formas que necesitas.

> **Conexión con DL**: Cuando entrenes tu primera red neuronal, todo se reducirá a `W @ x + b` repetido muchas veces. Dominar esto ahora te hará entender DL a un nivel más profundo.

---

## 📊 Progreso del Módulo

**Estado actual**: ✅ Fundamentos completos  
**Próximo**: Operaciones matriciales avanzadas  
**Estimado**: 60-90 minutos para dominar este módulo

---

**¡Sigue practicando! El álgebra lineal es la base de todo en AI. 🚀**

*Última actualización: 2025-10-18*

