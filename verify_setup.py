#!/usr/bin/env python3
"""
Script de verificación del entorno
Verifica que todas las dependencias estén instaladas correctamente.
"""

import sys

def check_python_version():
    """Verifica que la versión de Python sea compatible."""
    version = sys.version_info
    print(f"✓ Python {version.major}.{version.minor}.{version.micro}")
    
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print("⚠️  Advertencia: Se recomienda Python 3.8 o superior")
        return False
    return True

def check_package(package_name, import_name=None):
    """Verifica si un paquete está instalado."""
    if import_name is None:
        import_name = package_name
    
    try:
        module = __import__(import_name)
        version = getattr(module, '__version__', 'desconocida')
        print(f"✓ {package_name} (versión: {version})")
        return True
    except ImportError:
        print(f"✗ {package_name} - NO INSTALADO")
        return False

def main():
    """Función principal."""
    print("=" * 60)
    print("Verificación del Entorno - AI Engineer Learning Path")
    print("=" * 60)
    print()
    
    # Verificar Python
    print("1. Versión de Python:")
    check_python_version()
    print()
    
    # Paquetes esenciales
    print("2. Paquetes Esenciales:")
    essential_packages = [
        ('numpy', 'numpy'),
        ('pandas', 'pandas'),
        ('matplotlib', 'matplotlib'),
        ('seaborn', 'seaborn'),
        ('scikit-learn', 'sklearn'),
        ('scipy', 'scipy'),
    ]
    
    essential_ok = all(check_package(pkg, imp) for pkg, imp in essential_packages)
    print()
    
    # Paquetes opcionales (Deep Learning)
    print("3. Paquetes de Deep Learning (Opcionales):")
    dl_packages = [
        ('tensorflow', 'tensorflow'),
        ('torch', 'torch'),
    ]
    
    for pkg, imp in dl_packages:
        check_package(pkg, imp)
    print()
    
    # Jupyter
    print("4. Entorno Interactivo:")
    check_package('jupyter', 'jupyter')
    check_package('ipython', 'IPython')
    print()
    
    # Resumen
    print("=" * 60)
    if essential_ok:
        print("✓ ¡Entorno configurado correctamente!")
        print("  Puedes comenzar con: python basic_concepts/linear_algebra/vectors_and_matrices.py")
    else:
        print("⚠️  Faltan algunos paquetes esenciales")
        print("  Instala las dependencias con: pip install -r requirements.txt")
    print("=" * 60)

if __name__ == "__main__":
    main()

