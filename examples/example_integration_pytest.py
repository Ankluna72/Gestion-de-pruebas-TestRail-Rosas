"""
Ejemplo: Integración con pytest
Demuestra cómo integrar TestRail Manager con pytest para reportar resultados automáticamente
"""

import sys
import os
import pytest
from datetime import datetime

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from testrail_manager import TestRailManager
from config import TestRailConfig


# ============== CONFIGURACIÓN GLOBAL ==============

# Variable global para el manager de TestRail
testrail_manager = None
test_run_id = None


def setup_module():
    """Configuración inicial antes de ejecutar las pruebas"""
    global testrail_manager, test_run_id
    
    if not TestRailConfig.validate_config():
        pytest.skip("TestRail no está configurado correctamente")
    
    # Inicializar manager
    testrail_manager = TestRailManager(
        base_url=TestRailConfig.BASE_URL,
        username=TestRailConfig.USERNAME,
        api_key=TestRailConfig.API_KEY
    )
    
    # Crear un test run para esta ejecución
    try:
        projects = testrail_manager.get_projects()
        if projects:
            project_id = projects[0]['id']
            suites = testrail_manager.get_suites(project_id)
            
            if suites:
                suite_id = suites[0]['id']
                run_name = f"Pytest Run - {datetime.now().strftime('%Y-%m-%d %H:%M')}"
                
                run = testrail_manager.create_run(
                    project_id=project_id,
                    suite_id=suite_id,
                    name=run_name,
                    description="Test run ejecutado con pytest + TestRail Manager",
                    include_all=False,
                    case_ids=[]  # Se pueden especificar casos específicos
                )
                test_run_id = run['id']
                print(f"\n✓ Test run creado: {run_name} (ID: {test_run_id})")
    except Exception as e:
        print(f"⚠️  No se pudo crear test run: {e}")


def teardown_module():
    """Limpieza después de ejecutar todas las pruebas"""
    global testrail_manager, test_run_id
    
    if testrail_manager and test_run_id:
        try:
            # Generar reporte
            stats = testrail_manager.get_run_statistics(test_run_id)
            print(f"\n{'='*50}")
            print("RESUMEN DE EJECUCIÓN")
            print(f"{'='*50}")
            print(f"Total: {stats['total_tests']}")
            print(f"✓ Pasadas: {stats['passed']}")
            print(f"✗ Fallidas: {stats['failed']}")
            print(f"Tasa de éxito: {stats['pass_rate']:.2f}%")
            print(f"{'='*50}\n")
            
            # Opcionalmente cerrar el run
            # testrail_manager.close_run(test_run_id)
            
        except Exception as e:
            print(f"⚠️  Error al generar reporte: {e}")


def report_result_to_testrail(case_id: int, status_id: int, comment: str, elapsed: str = ""):
    """
    Reporta el resultado de una prueba a TestRail
    
    Args:
        case_id: ID del caso en TestRail
        status_id: ID del estado (1=Passed, 5=Failed)
        comment: Comentario del resultado
        elapsed: Tiempo transcurrido
    """
    global testrail_manager, test_run_id
    
    if testrail_manager and test_run_id:
        try:
            testrail_manager.add_result_for_case(
                run_id=test_run_id,
                case_id=case_id,
                status_id=status_id,
                comment=comment,
                elapsed=elapsed
            )
        except Exception as e:
            print(f"⚠️  Error al reportar a TestRail: {e}")


# ============== TESTS DE EJEMPLO ==============

class TestLogin:
    """Suite de pruebas para funcionalidad de Login"""
    
    def test_login_exitoso(self):
        """
        Prueba de login exitoso con credenciales válidas
        TestRail Case ID: C1 (ajustar según tu proyecto)
        """
        # Simular prueba de login
        usuario = "test@ejemplo.com"
        password = "password123"
        
        # Lógica de prueba aquí
        resultado = self._simular_login(usuario, password)
        
        # Verificación
        assert resultado['success'] is True, "Login debería ser exitoso"
        assert resultado['user_id'] is not None, "Debería retornar user_id"
        
        # Reportar a TestRail (ajustar case_id según tu proyecto)
        # report_result_to_testrail(
        #     case_id=1,
        #     status_id=TestRailConfig.STATUS_PASSED,
        #     comment="✓ Login exitoso verificado correctamente",
        #     elapsed="500ms"
        # )
    
    def test_login_credenciales_invalidas(self):
        """
        Prueba de login con credenciales inválidas
        TestRail Case ID: C2 (ajustar según tu proyecto)
        """
        usuario = "invalido@ejemplo.com"
        password = "wrongpassword"
        
        resultado = self._simular_login(usuario, password)
        
        assert resultado['success'] is False, "Login debería fallar"
        assert "error" in resultado, "Debería retornar mensaje de error"
        assert resultado['error'] == "Credenciales inválidas"
        
        # Reportar a TestRail
        # report_result_to_testrail(
        #     case_id=2,
        #     status_id=TestRailConfig.STATUS_PASSED,
        #     comment="✓ Error de credenciales manejado correctamente",
        #     elapsed="300ms"
        # )
    
    def test_login_campos_vacios(self):
        """
        Prueba de login con campos vacíos
        TestRail Case ID: C3 (ajustar según tu proyecto)
        """
        resultado = self._simular_login("", "")
        
        assert resultado['success'] is False
        assert "error" in resultado
        assert "requeridos" in resultado['error'].lower()
        
        # Reportar a TestRail
        # report_result_to_testrail(
        #     case_id=3,
        #     status_id=TestRailConfig.STATUS_PASSED,
        #     comment="✓ Validación de campos requeridos funciona correctamente",
        #     elapsed="200ms"
        # )
    
    @staticmethod
    def _simular_login(usuario: str, password: str) -> dict:
        """Simula la lógica de login (reemplazar con lógica real)"""
        if not usuario or not password:
            return {
                'success': False,
                'error': 'Usuario y contraseña son requeridos'
            }
        
        if usuario == "test@ejemplo.com" and password == "password123":
            return {
                'success': True,
                'user_id': 12345,
                'token': 'fake-jwt-token'
            }
        
        return {
            'success': False,
            'error': 'Credenciales inválidas'
        }


class TestCarritoCompras:
    """Suite de pruebas para funcionalidad de Carrito de Compras"""
    
    def test_agregar_producto(self):
        """Prueba agregar producto al carrito"""
        carrito = []
        producto = {'id': 1, 'nombre': 'Laptop', 'precio': 999.99}
        
        carrito.append(producto)
        
        assert len(carrito) == 1
        assert carrito[0]['id'] == 1
        
        # report_result_to_testrail(
        #     case_id=4,
        #     status_id=TestRailConfig.STATUS_PASSED,
        #     comment="✓ Producto agregado correctamente al carrito"
        # )
    
    def test_calcular_total(self):
        """Prueba cálculo de total del carrito"""
        carrito = [
            {'id': 1, 'precio': 100.00},
            {'id': 2, 'precio': 50.50},
            {'id': 3, 'precio': 25.25}
        ]
        
        total = sum(item['precio'] for item in carrito)
        
        assert total == 175.75
        
        # report_result_to_testrail(
        #     case_id=5,
        #     status_id=TestRailConfig.STATUS_PASSED,
        #     comment="✓ Cálculo de total verificado correctamente"
        # )


# ============== FIXTURE PERSONALIZADO PARA TESTRAIL ==============

@pytest.fixture(autouse=True)
def testrail_reporter(request):
    """
    Fixture que reporta automáticamente los resultados a TestRail
    Uso: Agregar marker @pytest.mark.testrail(case_id=123)
    """
    yield
    
    # Obtener el marker testrail si existe
    marker = request.node.get_closest_marker('testrail')
    if marker and testrail_manager and test_run_id:
        case_id = marker.kwargs.get('case_id')
        
        if case_id:
            # Determinar el resultado
            if hasattr(request.node, 'rep_call'):
                test_failed = request.node.rep_call.failed
                test_passed = request.node.rep_call.passed
                
                if test_passed:
                    status_id = TestRailConfig.STATUS_PASSED
                    comment = f"✓ Test pasó: {request.node.name}"
                else:
                    status_id = TestRailConfig.STATUS_FAILED
                    comment = f"✗ Test falló: {request.node.name}"
                    if hasattr(request.node.rep_call, 'longrepr'):
                        comment += f"\n\n{request.node.rep_call.longrepr}"
                
                report_result_to_testrail(
                    case_id=case_id,
                    status_id=status_id,
                    comment=comment
                )


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Hook para capturar el resultado de cada test"""
    outcome = yield
    rep = outcome.get_result()
    setattr(item, f"rep_{rep.when}", rep)


# ============== TESTS CON MARKER TESTRAIL ==============

# @pytest.mark.testrail(case_id=10)
# def test_ejemplo_con_marker():
#     """Test que usa el marker para reportar automáticamente"""
#     assert 1 + 1 == 2


if __name__ == "__main__":
    # Ejecutar tests con pytest
    pytest.main([__file__, "-v", "-s"])
