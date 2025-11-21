"""
Ejemplo básico de uso de TestRail Manager
Demuestra las operaciones fundamentales con la API de TestRail
"""

import sys
import os

# Agregar el directorio padre al path para importar testrail_manager
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from testrail_manager import TestRailManager
from config import TestRailConfig


def ejemplo_basico():
    """Ejemplo básico de operaciones con TestRail"""
    
    print("=== EJEMPLO BÁSICO DE TESTRAIL MANAGER ===\n")
    
    # Validar configuración
    if not TestRailConfig.validate_config():
        print("\n❌ Por favor, configura las credenciales en el archivo .env")
        return
    
    # Inicializar el manager
    manager = TestRailManager(
        base_url=TestRailConfig.BASE_URL,
        username=TestRailConfig.USERNAME,
        api_key=TestRailConfig.API_KEY
    )
    
    try:
        # 1. Listar todos los proyectos
        print("📁 Obteniendo proyectos...")
        projects = manager.get_projects()
        print(f"✓ Encontrados {len(projects)} proyectos:")
        for project in projects[:3]:  # Mostrar solo los primeros 3
            print(f"  - ID: {project['id']}, Nombre: {project['name']}")
        
        if not projects:
            print("\n⚠️  No hay proyectos disponibles. Crea uno primero.")
            return
        
        # Seleccionar el primer proyecto
        project_id = projects[0]['id']
        project_name = projects[0]['name']
        print(f"\n📂 Trabajando con proyecto: {project_name} (ID: {project_id})")
        
        # 2. Obtener suites del proyecto
        print("\n📋 Obteniendo suites de prueba...")
        suites = manager.get_suites(project_id)
        print(f"✓ Encontradas {len(suites)} suites:")
        for suite in suites[:3]:
            print(f"  - ID: {suite['id']}, Nombre: {suite['name']}")
        
        if suites:
            suite_id = suites[0]['id']
            
            # 3. Obtener casos de prueba
            print(f"\n📝 Obteniendo casos de prueba de la suite {suite_id}...")
            cases = manager.get_cases(project_id, suite_id)
            print(f"✓ Encontrados {len(cases)} casos de prueba:")
            for case in cases[:5]:  # Mostrar solo los primeros 5
                print(f"  - ID: {case['id']}, Título: {case['title']}")
        
        # 4. Obtener test runs
        print(f"\n🏃 Obteniendo test runs del proyecto...")
        runs = manager.get_runs(project_id)
        print(f"✓ Encontrados {len(runs)} test runs:")
        for run in runs[:3]:
            print(f"  - ID: {run['id']}, Nombre: {run['name']}")
        
        # 5. Obtener estados y prioridades disponibles
        print("\n📊 Obteniendo metadatos de TestRail...")
        statuses = manager.get_statuses()
        print(f"✓ Estados disponibles:")
        for status in statuses:
            print(f"  - ID: {status['id']}, Nombre: {status['name']}")
        
        priorities = manager.get_priorities()
        print(f"\n✓ Prioridades disponibles:")
        for priority in priorities:
            print(f"  - ID: {priority['id']}, Nombre: {priority['name']}")
        
        print("\n✅ Ejemplo completado exitosamente!")
        
    except Exception as e:
        print(f"\n❌ Error durante la ejecución: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    ejemplo_basico()
