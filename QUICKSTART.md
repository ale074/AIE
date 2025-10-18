# 🚀 Guía de Inicio Rápido

## 📋 Prerrequisitos

- Python 3.8 o superior
- pip (gestor de paquetes de Python)
- Git (opcional, pero recomendado)

## ⚡ Configuración en 5 Minutos

### 1. Verificar Python
```bash
python3 --version
# Debe mostrar Python 3.8 o superior
```

### 2. Crear un entorno virtual (Recomendado)
```bash
# Navega al directorio del proyecto
cd /home/alex/projects/AIE

# Crea el entorno virtual
python3 -m venv venv

# Activa el entorno virtual
source venv/bin/activate  # En Linux/Mac
# venv\Scripts\activate   # En Windows
```

### 3. Instalar dependencias
```bash
# Con el entorno virtual activado:
pip install -r requirements.txt
```

### 4. Verificar instalación
```bash
python3 verify_setup.py
```

Deberías ver ✓ en todos los paquetes esenciales.

## 🎓 Primer Paso: Álgebra Lineal

Una vez configurado el entorno, comienza con el primer módulo:

```bash
cd basic_concepts/linear_algebra
python3 vectors_and_matrices.py
```

### Qué esperar:
- Verás ejemplos de vectores y matrices
- Observarás las diferentes formas (shapes)
- Aprenderás sobre transposición

### Lee la documentación:
```bash
cat README.md  # O abre el archivo en tu editor
```

## 📚 Siguientes Pasos

1. **Completa los ejercicios** marcados con `# tarea:` en el código
2. **Experimenta** modificando los ejemplos
3. **Lee el README** de cada módulo antes de empezar
4. **Sigue el orden** propuesto en el README principal

## 🗺️ Navegando el Proyecto

```
AIE/
├── readme.md              ← Comienza aquí: Overview completo
├── QUICKSTART.md          ← Estás aquí
├── RESOURCES.md           ← Recursos externos de aprendizaje
├── CONTRIBUTING.md        ← Guía de estilo y contribución
├── CHANGELOG.md           ← Historial de cambios
├── requirements.txt       ← Dependencias del proyecto
├── verify_setup.py        ← Script de verificación
│
└── basic_concepts/
    └── linear_algebra/
        ├── README.md      ← Guía del módulo
        └── vectors_and_matrices.py  ← Tu primer script
```

## 🆘 Solución de Problemas

### Problema: ModuleNotFoundError
**Solución:** Asegúrate de haber instalado las dependencias:
```bash
pip install -r requirements.txt
```

### Problema: El entorno virtual no se activa
**Solución Linux/Mac:**
```bash
source venv/bin/activate
```
**Solución Windows:**
```bash
venv\Scripts\activate
```

### Problema: "python" no encontrado
**Solución:** Usa `python3` en lugar de `python`:
```bash
python3 script.py
```

### Problema: Permisos en Linux/Mac
**Solución:** Asegúrate de que los scripts son ejecutables:
```bash
chmod +x verify_setup.py
```

## 💡 Consejos para el Aprendizaje

### 1. Aprende Activamente
- No solo leas el código, ejecútalo
- Modifica los parámetros y observa qué cambia
- Intenta predecir el output antes de ejecutar

### 2. Usa Jupyter Notebooks
Para experimentación interactiva:
```bash
jupyter notebook
# O también:
jupyter lab
```

### 3. Documenta tu Aprendizaje
- Crea tus propios ejemplos
- Comenta el código con tus observaciones
- Mantén un diario de aprendizaje

### 4. Practica Regularmente
- Dedica tiempo consistente cada día
- Mejor 30 minutos diarios que 3 horas una vez a la semana
- La consistencia es clave

### 5. No Tengas Miedo de Experimentar
- Romper el código es parte del aprendizaje
- Experimenta con diferentes valores
- Pregúntate: "¿Qué pasa si...?"

## 🎯 Tu Primera Sesión de Aprendizaje

**Duración estimada: 30-45 minutos**

1. ✅ Configura el entorno (10 min)
2. ✅ Ejecuta `verify_setup.py` (2 min)
3. ✅ Lee `basic_concepts/linear_algebra/README.md` (10 min)
4. ✅ Ejecuta `vectors_and_matrices.py` (5 min)
5. ✅ Completa el ejercicio marcado con `# tarea:` (10-15 min)
6. ✅ Experimenta modificando el código (10 min)

## 📬 ¿Necesitas Ayuda?

- Consulta la [documentación oficial de NumPy](https://numpy.org/doc/)
- Revisa [RESOURCES.md](RESOURCES.md) para recursos adicionales
- Lee [CONTRIBUTING.md](CONTRIBUTING.md) si quieres contribuir

## 🎉 ¡Estás Listo!

Has configurado tu entorno de aprendizaje para convertirte en un AI Engineer. 

**El viaje de mil millas comienza con un solo paso.** 🚀

---

**Próximo paso:** Ejecuta tu primer script con:
```bash
cd basic_concepts/linear_algebra && python3 vectors_and_matrices.py
```

¡Buena suerte en tu viaje de aprendizaje! 💪

