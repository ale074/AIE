# 📐 Estándares y Lineamientos de Código

## 🎯 Principios Fundamentales

Este documento establece los estándares de código que deben seguirse en todo el proyecto AIE. Estos principios garantizan código mantenible, escalable y de alta calidad.

---

## 🏛️ Clean Architecture

### Principios de Clean Architecture

**Regla de Dependencia**: Las dependencias deben apuntar hacia adentro. El código de capas internas no debe conocer nada de las capas externas.

```
┌─────────────────────────────────────┐
│   Frameworks & Drivers (External)  │  ← UI, DB, Web, Devices
├─────────────────────────────────────┤
│   Interface Adapters              │  ← Controllers, Presenters, Gateways
├─────────────────────────────────────┤
│   Application Business Rules      │  ← Use Cases
├─────────────────────────────────────┤
│   Enterprise Business Rules       │  ← Entities
└─────────────────────────────────────┘
```

### Estructura de Directorios Sugerida

```
module_name/
├── domain/              # Reglas de negocio (Entities, Value Objects)
│   ├── entities/
│   └── interfaces/      # Contratos/Abstracciones
├── application/         # Casos de uso (Use Cases)
│   └── use_cases/
├── infrastructure/      # Implementaciones concretas
│   ├── repositories/
│   └── external/
└── presentation/        # Capa de presentación (UI, API)
    └── controllers/
```

### Aplicación en Python para ML

```python
# ❌ MAL - Acoplamiento directo
class ModelTrainer:
    def train(self, data):
        # Lógica de negocio mezclada con implementación
        df = pd.read_csv("data.csv")
        model = RandomForestClassifier()
        model.fit(df[['feature1', 'feature2']], df['target'])
        return model

# ✅ BIEN - Separación de responsabilidades
class ModelTrainer:
    def __init__(self, data_repository: DataRepository, model: Model):
        self._data_repository = data_repository
        self._model = model
    
    def train(self, dataset_id: str) -> TrainedModel:
        # Lógica de negocio pura
        data = self._data_repository.get_training_data(dataset_id)
        trained_model = self._model.fit(data.features, data.targets)
        return trained_model
```

---

## 🧹 Clean Code

### Principios Generales

1. **Nombres Significativos**
   ```python
   # ❌ MAL
   def calc(x, y):
       return x * y + 0.1
   
   # ✅ BIEN
   def calculate_adjusted_price(base_price: float, tax_rate: float) -> float:
       """Calcula el precio con impuestos aplicados."""
       return base_price * tax_rate + base_price
   ```

2. **Funciones Pequeñas y Enfocadas**
   ```python
   # ❌ MAL - Función que hace demasiado
   def process_data(df):
       # Limpieza
       df = df.dropna()
       df['age'] = df['age'].fillna(df['age'].mean())
       # Transformación
       df['age_group'] = pd.cut(df['age'], bins=[0, 18, 65, 100])
       # Guardado
       df.to_csv('processed.csv')
       return df
   
   # ✅ BIEN - Funciones separadas con responsabilidades únicas
   def clean_missing_values(df: pd.DataFrame) -> pd.DataFrame:
       """Elimina filas con valores nulos y rellena columna age."""
       df = df.dropna()
       df['age'] = df['age'].fillna(df['age'].mean())
       return df
   
   def create_age_groups(df: pd.DataFrame) -> pd.DataFrame:
       """Crea categorías de edad."""
       df['age_group'] = pd.cut(df['age'], bins=[0, 18, 65, 100])
       return df
   
   def save_dataframe(df: pd.DataFrame, filepath: str) -> None:
       """Guarda el DataFrame en formato CSV."""
       df.to_csv(filepath)
   ```

3. **Evitar Comentarios Innecesarios**
   ```python
   # ❌ MAL
   # Incrementa el contador en 1
   counter += 1
   
   # ✅ BIEN - El código se explica por sí mismo
   def increment_epoch_counter(self):
       self.current_epoch += 1
   ```

4. **DRY (Don't Repeat Yourself)**
   ```python
   # ❌ MAL
   train_accuracy = correct_train / total_train
   val_accuracy = correct_val / total_val
   test_accuracy = correct_test / total_test
   
   # ✅ BIEN
   def calculate_accuracy(correct: int, total: int) -> float:
       """Calcula la precisión como proporción de predicciones correctas."""
       return correct / total if total > 0 else 0.0
   
   train_accuracy = calculate_accuracy(correct_train, total_train)
   val_accuracy = calculate_accuracy(correct_val, total_val)
   test_accuracy = calculate_accuracy(correct_test, total_test)
   ```

### Estructura de Código Python

```python
"""
Módulo: nombre_modulo.py
Descripción breve del propósito del módulo.
"""

# Imports estándar
import os
import sys
from typing import List, Optional, Dict

# Imports de terceros
import numpy as np
import pandas as pd

# Imports locales
from domain.entities import Model
from application.interfaces import DataRepository

# Constantes
MAX_ITERATIONS = 1000
DEFAULT_LEARNING_RATE = 0.001

# Type aliases
Matrix = np.ndarray
Features = List[float]


class MiClase:
    """Docstring de la clase."""
    
    def __init__(self, param: str):
        """Inicializa la clase."""
        self._param = param  # Atributo privado
    
    def metodo_publico(self) -> str:
        """Docstring del método."""
        return self._metodo_privado()
    
    def _metodo_privado(self) -> str:
        """Método privado de implementación."""
        return self._param


def funcion_publica(param: int) -> int:
    """
    Función pública con documentación completa.
    
    Args:
        param: Descripción del parámetro.
    
    Returns:
        Descripción del valor de retorno.
    
    Raises:
        ValueError: Cuando param es negativo.
    """
    if param < 0:
        raise ValueError("El parámetro no puede ser negativo")
    return param * 2
```

---

## 🔷 Principios SOLID

### 1. Single Responsibility Principle (SRP)
**Una clase debe tener una, y solo una, razón para cambiar.**

```python
# ❌ MAL - Múltiples responsabilidades
class Model:
    def train(self, data):
        # Entrena el modelo
        pass
    
    def save_to_disk(self, path):
        # Guarda el modelo
        pass
    
    def log_metrics(self, metrics):
        # Registra métricas
        pass

# ✅ BIEN - Responsabilidades separadas
class ModelTrainer:
    """Responsable solo de entrenar modelos."""
    def train(self, data):
        pass

class ModelRepository:
    """Responsable solo de persistencia de modelos."""
    def save(self, model, path):
        pass

class MetricsLogger:
    """Responsable solo de logging de métricas."""
    def log(self, metrics):
        pass
```

### 2. Open/Closed Principle (OCP)
**Las entidades de software deben estar abiertas para extensión, pero cerradas para modificación.**

```python
# ❌ MAL - Requiere modificación para agregar nuevos modelos
class ModelTrainer:
    def train(self, model_type: str, data):
        if model_type == "random_forest":
            model = RandomForestClassifier()
        elif model_type == "svm":
            model = SVC()
        # Necesitas modificar este código para cada nuevo modelo
        return model.fit(data)

# ✅ BIEN - Extensible sin modificación
from abc import ABC, abstractmethod

class Model(ABC):
    """Interfaz base para modelos."""
    
    @abstractmethod
    def train(self, data):
        pass

class RandomForestModel(Model):
    def train(self, data):
        self._model = RandomForestClassifier()
        return self._model.fit(data.X, data.y)

class SVMModel(Model):
    def train(self, data):
        self._model = SVC()
        return self._model.fit(data.X, data.y)

class ModelTrainer:
    def train(self, model: Model, data):
        # Funciona con cualquier modelo que implemente la interfaz
        return model.train(data)
```

### 3. Liskov Substitution Principle (LSP)
**Los objetos de una subclase deben poder reemplazar objetos de la superclase sin romper la aplicación.**

```python
# ❌ MAL - Viola LSP
class Bird:
    def fly(self):
        return "Flying"

class Penguin(Bird):
    def fly(self):
        raise Exception("Penguins can't fly!")  # Rompe el contrato

# ✅ BIEN - Respeta LSP
class Bird(ABC):
    @abstractmethod
    def move(self):
        pass

class FlyingBird(Bird):
    def move(self):
        return self.fly()
    
    def fly(self):
        return "Flying"

class Penguin(Bird):
    def move(self):
        return self.swim()
    
    def swim(self):
        return "Swimming"
```

### 4. Interface Segregation Principle (ISP)
**Los clientes no deben ser forzados a depender de interfaces que no usan.**

```python
# ❌ MAL - Interfaz muy grande
class MachineLearningModel(ABC):
    @abstractmethod
    def train(self, data): pass
    
    @abstractmethod
    def predict(self, data): pass
    
    @abstractmethod
    def save(self, path): pass
    
    @abstractmethod
    def load(self, path): pass
    
    @abstractmethod
    def visualize(self): pass
    
    @abstractmethod
    def explain(self): pass

# ✅ BIEN - Interfaces segregadas
class Trainable(ABC):
    @abstractmethod
    def train(self, data): pass

class Predictable(ABC):
    @abstractmethod
    def predict(self, data): pass

class Persistable(ABC):
    @abstractmethod
    def save(self, path): pass
    @abstractmethod
    def load(self, path): pass

class Explainable(ABC):
    @abstractmethod
    def explain(self): pass

# Una clase puede implementar solo lo que necesita
class SimpleModel(Trainable, Predictable):
    def train(self, data):
        pass
    
    def predict(self, data):
        pass

class AdvancedModel(Trainable, Predictable, Persistable, Explainable):
    # Implementa todas las interfaces que necesita
    pass
```

### 5. Dependency Inversion Principle (DIP)
**Depender de abstracciones, no de concreciones.**

```python
# ❌ MAL - Dependencia de implementación concreta
class ModelTrainer:
    def __init__(self):
        self.data_loader = CSVDataLoader()  # Acoplamiento fuerte
    
    def train(self):
        data = self.data_loader.load()
        # ...

# ✅ BIEN - Dependencia de abstracción
class DataLoader(ABC):
    @abstractmethod
    def load(self) -> pd.DataFrame:
        pass

class CSVDataLoader(DataLoader):
    def load(self) -> pd.DataFrame:
        return pd.read_csv("data.csv")

class DatabaseDataLoader(DataLoader):
    def load(self) -> pd.DataFrame:
        # Carga desde base de datos
        pass

class ModelTrainer:
    def __init__(self, data_loader: DataLoader):  # Inyección de dependencia
        self._data_loader = data_loader
    
    def train(self):
        data = self._data_loader.load()
        # ...

# Uso
trainer = ModelTrainer(CSVDataLoader())  # Fácil de cambiar
```

---

## 📝 Convenciones de Código Python

### Nomenclatura

- **Variables y funciones**: `snake_case`
  ```python
  learning_rate = 0.01
  def calculate_loss(predictions, targets):
      pass
  ```

- **Clases**: `PascalCase`
  ```python
  class NeuralNetwork:
      pass
  ```

- **Constantes**: `UPPER_SNAKE_CASE`
  ```python
  MAX_EPOCHS = 100
  DEFAULT_BATCH_SIZE = 32
  ```

- **Métodos/atributos privados**: Prefijo `_`
  ```python
  class Model:
      def __init__(self):
          self._weights = None  # Privado
      
      def _initialize_weights(self):  # Privado
          pass
  ```

### Type Hints

Siempre usar type hints para mejorar la legibilidad:

```python
from typing import List, Dict, Optional, Tuple, Union

def train_model(
    features: np.ndarray,
    targets: np.ndarray,
    epochs: int = 100,
    learning_rate: float = 0.01
) -> Dict[str, float]:
    """Entrena un modelo y retorna métricas."""
    metrics: Dict[str, float] = {}
    # ...
    return metrics
```

### Docstrings

Usar Google Style o NumPy Style:

```python
def preprocess_data(
    data: pd.DataFrame,
    normalize: bool = True,
    remove_outliers: bool = False
) -> pd.DataFrame:
    """
    Preprocesa los datos aplicando transformaciones.
    
    Args:
        data: DataFrame con los datos crudos.
        normalize: Si True, normaliza las características numéricas.
        remove_outliers: Si True, elimina outliers usando IQR.
    
    Returns:
        DataFrame con los datos procesados.
    
    Raises:
        ValueError: Si el DataFrame está vacío.
    
    Example:
        >>> df = pd.DataFrame({'age': [25, 30, 35]})
        >>> processed = preprocess_data(df, normalize=True)
    """
    if data.empty:
        raise ValueError("El DataFrame no puede estar vacío")
    
    # Implementación
    return data
```

---

## 🧪 Testing

### Principios de Testing

1. **Arrange, Act, Assert (AAA)**
   ```python
   def test_calculate_accuracy():
       # Arrange
       correct_predictions = 80
       total_predictions = 100
       
       # Act
       accuracy = calculate_accuracy(correct_predictions, total_predictions)
       
       # Assert
       assert accuracy == 0.8
   ```

2. **Tests Independientes**
   ```python
   # ✅ BIEN - Cada test es independiente
   def test_train_with_valid_data():
       model = Model()
       data = create_test_data()
       result = model.train(data)
       assert result.success
   
   def test_train_with_invalid_data():
       model = Model()
       invalid_data = None
       with pytest.raises(ValueError):
           model.train(invalid_data)
   ```

3. **Nombres Descriptivos**
   ```python
   def test_model_should_raise_error_when_training_with_empty_dataset():
       pass
   
   def test_preprocessing_should_normalize_features_to_zero_one_range():
       pass
   ```

---

## 🎨 Patrones de Diseño Aplicados a ML

### Factory Pattern

```python
class ModelFactory:
    """Crea instancias de modelos según configuración."""
    
    @staticmethod
    def create_model(model_type: str, **kwargs) -> Model:
        if model_type == "random_forest":
            return RandomForestModel(**kwargs)
        elif model_type == "neural_network":
            return NeuralNetworkModel(**kwargs)
        else:
            raise ValueError(f"Tipo de modelo desconocido: {model_type}")
```

### Strategy Pattern

```python
class TrainingStrategy(ABC):
    @abstractmethod
    def train(self, model, data):
        pass

class BatchTraining(TrainingStrategy):
    def train(self, model, data):
        # Entrenamiento por lotes
        pass

class OnlineTraining(TrainingStrategy):
    def train(self, model, data):
        # Entrenamiento online
        pass

class Trainer:
    def __init__(self, strategy: TrainingStrategy):
        self._strategy = strategy
    
    def train(self, model, data):
        return self._strategy.train(model, data)
```

### Observer Pattern (para logging y monitoring)

```python
class TrainingObserver(ABC):
    @abstractmethod
    def update(self, metrics: Dict[str, float]):
        pass

class ConsoleLogger(TrainingObserver):
    def update(self, metrics: Dict[str, float]):
        print(f"Metrics: {metrics}")

class MLFlowLogger(TrainingObserver):
    def update(self, metrics: Dict[str, float]):
        mlflow.log_metrics(metrics)

class Trainer:
    def __init__(self):
        self._observers: List[TrainingObserver] = []
    
    def attach(self, observer: TrainingObserver):
        self._observers.append(observer)
    
    def _notify(self, metrics: Dict[str, float]):
        for observer in self._observers:
            observer.update(metrics)
```

---

## ✅ Checklist de Código

Antes de hacer commit, verifica:

- [ ] El código sigue los principios SOLID
- [ ] Las funciones tienen una sola responsabilidad
- [ ] Los nombres son descriptivos y significativos
- [ ] Hay type hints en funciones públicas
- [ ] Las docstrings están completas
- [ ] No hay código duplicado (DRY)
- [ ] Las dependencias están inyectadas, no hardcodeadas
- [ ] El código está testeado
- [ ] No hay "magic numbers" (usar constantes nombradas)
- [ ] Los imports están organizados (stdlib, third-party, local)

---

**Última actualización**: Octubre 2025

