"""
Script de inicio rápido para TestRail Manager
Ejecuta este script para verificar la instalación y configuración
"""

import sys
import os

# Verificar versión de Python
if sys.version_info < (3, 7):
    print("❌ Error: Se requiere Python 3.7 o superior")
    print(f"   Tu versión: Python {sys.version}")
    sys.exit(1)

print("✓ Python versión correcta")

# Verificar dependencias
try:
    import requests
    print("✓ requests instalado")
except ImportError:
    print("❌ requests no instalado. Ejecuta: pip install requests")
    sys.exit(1)

try:
    import dotenv
    print("✓ python-dotenv instalado")
except ImportError:
    print("❌ python-dotenv no instalado. Ejecuta: pip install python-dotenv")
    sys.exit(1)

# Verificar archivo .env
if not os.path.exists('.env'):
    print("\n⚠️  Archivo .env no encontrado")
    print("   1. Copia .env.example como .env")
    print("   2. Completa tus credenciales de TestRail")
    print("\nEjemplo:")
    print("   copy .env.example .env  # Windows")
    print("   cp .env.example .env    # Linux/Mac")
    sys.exit(1)

print("✓ Archivo .env encontrado")

# Verificar configuración
from config import TestRailConfig

print("\n" + "="*50)
print("VERIFICANDO CONFIGURACIÓN")
print("="*50)

if TestRailConfig.validate_config():
    print("\n✅ Configuración válida!")
    TestRailConfig.print_config()
    
    print("\n" + "="*50)
    print("PROBANDO CONEXIÓN CON TESTRAIL")
    print("="*50)
    
    try:
        from testrail_manager import TestRailManager
        
        manager = TestRailManager(
            base_url=TestRailConfig.BASE_URL,
            username=TestRailConfig.USERNAME,
            api_key=TestRailConfig.API_KEY
        )
        
        projects = manager.get_projects()
        print(f"\n✅ Conexión exitosa!")
        print(f"   Se encontraron {len(projects)} proyecto(s)")
        
        if projects:
            print("\nProyectos disponibles:")
            for project in projects[:5]:
                print(f"   • {project['name']} (ID: {project['id']})")
        
        print("\n" + "="*50)
        print("¡TODO LISTO PARA USAR TESTRAIL MANAGER!")
        print("="*50)
        print("\nPróximos pasos:")
        print("  1. Revisa los ejemplos en la carpeta 'examples/'")
        print("  2. Ejecuta: python examples/example_basic.py")
        print("  3. Consulta el README.md para más información")
        
    except Exception as e:
        print(f"\n❌ Error al conectar con TestRail: {e}")
        print("\nVerifica:")
        print("  1. La URL de TestRail es correcta")
        print("  2. El usuario y API Key son válidos")
        print("  3. Tienes permisos en TestRail")
        sys.exit(1)
else:
    print("\n❌ Configuración incompleta")
    print("   Edita el archivo .env con tus credenciales")
    sys.exit(1)
