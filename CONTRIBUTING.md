# Guía de Contribución

## 📝 Principios del Proyecto

Este es un proyecto educativo diseñado para aprender AI Engineering desde los fundamentos. Cada contribución debe seguir estos principios:

1. **Claridad sobre Eficiencia**: El código debe ser fácil de entender, incluso si no es la implementación más eficiente
2. **Comentarios Abundantes**: Explica el "por qué", no solo el "qué"
3. **Progresión Lógica**: Los conceptos deben construirse uno sobre otro
4. **Ejemplos Prácticos**: Cada concepto debe tener ejemplos aplicados a casos reales

## 🎨 Estilo de Código

### Python
- Seguir PEP 8
- Usar nombres de variables descriptivos en español para mantener consistencia
- Incluir docstrings en funciones y clases
- Comentarios en español

### Estructura de Archivos

```python
"""
Título del Módulo
Descripción breve de qué cubre este módulo.
"""

import numpy as np
import pandas as pd

# --- 1. Concepto Principal ---
# Explicación del primer concepto

# Código de ejemplo
ejemplo = np.array([1, 2, 3])

print("Descripción del Output:")
print(ejemplo)

# --- 2. Siguiente Concepto ---
# Explicación del siguiente concepto

# Más código...

# --- Ejercicios ---
# tarea: Descripción clara de lo que el estudiante debe hacer
```

## 📁 Organización de Carpetas

Cada módulo debe tener:
- `README.md`: Explicación completa del módulo
- Scripts `.py`: Código ejecutable con ejemplos
- (Opcional) `exercises/`: Ejercicios adicionales
- (Opcional) `solutions/`: Soluciones a los ejercicios

## 🔍 Checklist para Nuevas Contribuciones

- [ ] El código es ejecutable y funciona correctamente
- [ ] Incluye comentarios explicativos en español
- [ ] Sigue la estructura del proyecto
- [ ] Actualiza el README correspondiente
- [ ] Actualiza el CHANGELOG.md
- [ ] Incluye ejemplos prácticos
- [ ] Incluye al menos un ejercicio (marcado con `# tarea:`)

## 📚 Añadir Nuevo Contenido

### 1. Nuevo Concepto en Módulo Existente
1. Crea un nuevo archivo `.py` en la carpeta correspondiente
2. Sigue la estructura de código establecida
3. Actualiza el `README.md` del módulo

### 2. Nuevo Módulo
1. Crea una nueva carpeta bajo la categoría apropiada
2. Crea un `README.md` explicativo
3. Añade scripts de ejemplo
4. Actualiza el `README.md` principal del proyecto

## 🐛 Reportar Errores

Si encuentras errores:
1. Describe el error claramente
2. Incluye el código que causa el problema
3. Indica el resultado esperado vs el resultado actual
4. Incluye tu versión de Python y las librerías relevantes

## 💡 Sugerencias de Mejora

Las sugerencias son bienvenidas para:
- Nuevos temas a cubrir
- Mejores explicaciones de conceptos existentes
- Ejercicios adicionales
- Recursos de aprendizaje complementarios

---

**¡Gracias por contribuir al aprendizaje en AI Engineering! 🚀**

