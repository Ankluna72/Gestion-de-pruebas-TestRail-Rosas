"""
Ejemplo: Crear y ejecutar un Test Run completo
Demuestra cómo crear un test run y agregar resultados de pruebas
"""

import sys
import os
from datetime import datetime

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from testrail_manager import TestRailManager
from config import TestRailConfig


def crear_y_ejecutar_test_run():
    """Crea un test run y agrega resultados de pruebas"""
    
    print("=== EJEMPLO: CREAR Y EJECUTAR TEST RUN ===\n")
    
    if not TestRailConfig.validate_config():
        print("❌ Por favor, configura las credenciales en el archivo .env")
        return
    
    manager = TestRailManager(
        base_url=TestRailConfig.BASE_URL,
        username=TestRailConfig.USERNAME,
        api_key=TestRailConfig.API_KEY
    )
    
    try:
        # 1. Obtener proyecto y suite
        projects = manager.get_projects()
        if not projects:
            print("❌ No hay proyectos disponibles")
            return
        
        project_id = projects[0]['id']
        project_name = projects[0]['name']
        print(f"📂 Proyecto seleccionado: {project_name}")
        
        suites = manager.get_suites(project_id)
        if not suites:
            print("❌ No hay suites disponibles en este proyecto")
            return
        
        suite_id = suites[0]['id']
        suite_name = suites[0]['name']
        print(f"📋 Suite seleccionada: {suite_name}")
        
        # 2. Crear un nuevo test run
        run_name = f"Test Run Automatizado - {datetime.now().strftime('%Y-%m-%d %H:%M')}"
        description = "Test run creado automáticamente mediante TestRail Manager"
        
        print(f"\n🏃 Creando test run: {run_name}...")
        run = manager.create_run(
            project_id=project_id,
            suite_id=suite_id,
            name=run_name,
            description=description,
            include_all=True  # Incluir todos los casos de la suite
        )
        
        run_id = run['id']
        print(f"✓ Test run creado exitosamente (ID: {run_id})")
        
        # 3. Obtener las pruebas del run
        print(f"\n📝 Obteniendo pruebas del test run...")
        tests = manager.get_tests(run_id)
        print(f"✓ Encontradas {len(tests)} pruebas")
        
        if len(tests) == 0:
            print("⚠️  No hay pruebas en este run")
            return
        
        # 4. Agregar resultados simulados a las primeras 3 pruebas
        print("\n📊 Agregando resultados de pruebas...")
        
        resultados_ejemplo = [
            {
                'test_id': tests[0]['id'],
                'status_id': TestRailConfig.STATUS_PASSED,
                'comment': '✓ Prueba ejecutada exitosamente. Todos los criterios pasaron.',
                'elapsed': '2m'
            },
            {
                'test_id': tests[1]['id'] if len(tests) > 1 else tests[0]['id'],
                'status_id': TestRailConfig.STATUS_FAILED,
                'comment': '✗ Prueba falló: Error en validación de datos.\nStack trace: ValueError at line 42',
                'elapsed': '1m 30s',
                'defects': 'BUG-123'
            },
            {
                'test_id': tests[2]['id'] if len(tests) > 2 else tests[0]['id'],
                'status_id': TestRailConfig.STATUS_PASSED,
                'comment': '✓ Funcionalidad verificada correctamente',
                'elapsed': '45s'
            }
        ]
        
        for i, resultado in enumerate(resultados_ejemplo, 1):
            if i > len(tests):
                break
            
            result = manager.add_result(
                test_id=resultado['test_id'],
                status_id=resultado['status_id'],
                comment=resultado['comment'],
                elapsed=resultado.get('elapsed', ''),
                defects=resultado.get('defects', '')
            )
            
            status_name = "PASSED" if resultado['status_id'] == 1 else "FAILED"
            print(f"  ✓ Resultado {i} agregado: {status_name}")
        
        # 5. Obtener estadísticas del run
        print("\n📈 Generando estadísticas del test run...")
        stats = manager.get_run_statistics(run_id)
        
        print(f"\n{'='*50}")
        print("ESTADÍSTICAS DEL TEST RUN")
        print(f"{'='*50}")
        print(f"Run: {stats['name']}")
        print(f"Total de pruebas: {stats['total_tests']}")
        print(f"✓ Pasadas: {stats['passed']}")
        print(f"✗ Fallidas: {stats['failed']}")
        print(f"⊘ Bloqueadas: {stats['blocked']}")
        print(f"↻ Para re-probar: {stats['retest']}")
        print(f"○ Sin probar: {stats['untested']}")
        print(f"Tasa de éxito: {stats['pass_rate']:.2f}%")
        print(f"{'='*50}")
        
        # 6. Generar reporte
        report_file = f"test_run_report_{run_id}.txt"
        print(f"\n📄 Generando reporte en archivo: {report_file}")
        manager.generate_run_report(run_id, report_file)
        
        # 7. Preguntar si cerrar el run
        print(f"\n⚠️  El test run '{run_name}' está activo.")
        print(f"   Para cerrarlo, usa: manager.close_run({run_id})")
        
        # Descomentar la siguiente línea si deseas cerrar el run automáticamente
        # manager.close_run(run_id)
        # print(f"✓ Test run cerrado")
        
        print("\n✅ Ejemplo completado exitosamente!")
        print(f"\n💡 TIP: Visita TestRail para ver los resultados en:")
        print(f"   {TestRailConfig.BASE_URL}/index.php?/runs/view/{run_id}")
        
    except Exception as e:
        print(f"\n❌ Error durante la ejecución: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    crear_y_ejecutar_test_run()
