"""
Ejemplo: Gestión de casos de prueba
Demuestra cómo crear, actualizar y organizar casos de prueba
"""

import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from testrail_manager import TestRailManager
from config import TestRailConfig


def gestionar_casos_de_prueba():
    """Ejemplo de gestión completa de casos de prueba"""
    
    print("=== EJEMPLO: GESTIÓN DE CASOS DE PRUEBA ===\n")
    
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
            print("💡 Primero crea un proyecto en TestRail")
            return
        
        project_id = projects[0]['id']
        project_name = projects[0]['name']
        print(f"📂 Proyecto: {project_name}")
        
        suites = manager.get_suites(project_id)
        if not suites:
            print("❌ No hay suites disponibles")
            print("💡 Creando una suite de ejemplo...")
            suite = manager.create_suite(
                project_id=project_id,
                name="Suite de Pruebas Automatizadas",
                description="Suite creada automáticamente para ejemplos"
            )
            suite_id = suite['id']
        else:
            suite_id = suites[0]['id']
            suite = suites[0]
        
        print(f"📋 Suite: {suite['name']} (ID: {suite_id})")
        
        # 2. Obtener o crear una sección
        print("\n📁 Gestionando secciones...")
        sections = manager.get_sections(project_id, suite_id)
        
        if not sections:
            print("  Creando sección de ejemplo...")
            section = manager.create_section(
                project_id=project_id,
                suite_id=suite_id,
                name="Casos de Prueba - Login",
                description="Pruebas del módulo de autenticación"
            )
            section_id = section['id']
            print(f"  ✓ Sección creada: {section['name']}")
        else:
            section_id = sections[0]['id']
            section = sections[0]
            print(f"  ✓ Usando sección existente: {section['name']}")
        
        # 3. Crear casos de prueba de ejemplo
        print("\n📝 Creando casos de prueba...")
        
        casos_ejemplo = [
            {
                'title': 'CP001 - Login exitoso con credenciales válidas',
                'template_id': 1,  # Test Case (Steps)
                'type_id': TestRailConfig.TYPE_FUNCTIONAL,
                'priority_id': TestRailConfig.PRIORITY_HIGH,
                'custom_steps': [
                    {
                        'content': '1. Abrir la página de login',
                        'expected': 'Se muestra el formulario de login'
                    },
                    {
                        'content': '2. Ingresar usuario válido',
                        'expected': 'El campo acepta el usuario'
                    },
                    {
                        'content': '3. Ingresar contraseña válida',
                        'expected': 'El campo acepta la contraseña (enmascarada)'
                    },
                    {
                        'content': '4. Hacer clic en el botón "Iniciar sesión"',
                        'expected': 'El usuario es redirigido al dashboard'
                    }
                ],
                'custom_preconds': 'Usuario registrado en el sistema',
                'estimate': '2m'
            },
            {
                'title': 'CP002 - Login fallido con credenciales inválidas',
                'template_id': 1,
                'type_id': TestRailConfig.TYPE_FUNCTIONAL,
                'priority_id': TestRailConfig.PRIORITY_HIGH,
                'custom_steps': [
                    {
                        'content': '1. Abrir la página de login',
                        'expected': 'Se muestra el formulario de login'
                    },
                    {
                        'content': '2. Ingresar usuario inválido',
                        'expected': 'El campo acepta el texto'
                    },
                    {
                        'content': '3. Ingresar contraseña incorrecta',
                        'expected': 'El campo acepta el texto'
                    },
                    {
                        'content': '4. Hacer clic en el botón "Iniciar sesión"',
                        'expected': 'Se muestra mensaje de error: "Credenciales inválidas"'
                    }
                ],
                'custom_preconds': 'Acceso a la página de login',
                'estimate': '1m'
            },
            {
                'title': 'CP003 - Recuperación de contraseña',
                'template_id': 1,
                'type_id': TestRailConfig.TYPE_FUNCTIONAL,
                'priority_id': TestRailConfig.PRIORITY_MEDIUM,
                'custom_steps': [
                    {
                        'content': '1. Hacer clic en "¿Olvidaste tu contraseña?"',
                        'expected': 'Se muestra el formulario de recuperación'
                    },
                    {
                        'content': '2. Ingresar email registrado',
                        'expected': 'El campo acepta el email'
                    },
                    {
                        'content': '3. Hacer clic en "Enviar"',
                        'expected': 'Se muestra mensaje de confirmación y se envía email'
                    }
                ],
                'custom_preconds': 'Usuario con email registrado',
                'estimate': '3m'
            }
        ]
        
        casos_creados = []
        for caso_data in casos_ejemplo:
            try:
                # Verificar si ya existe un caso con este título
                casos_existentes = manager.get_cases(project_id, suite_id)
                existe = any(c['title'] == caso_data['title'] for c in casos_existentes)
                
                if existe:
                    print(f"  ⊙ Ya existe: {caso_data['title']}")
                    continue
                
                case = manager.create_case(section_id=section_id, **caso_data)
                casos_creados.append(case)
                print(f"  ✓ Creado: {case['title']} (ID: {case['id']})")
                
            except Exception as e:
                print(f"  ✗ Error al crear caso: {e}")
        
        # 4. Listar casos de prueba creados
        print(f"\n📋 Listando casos de prueba en la sección...")
        all_cases = manager.get_cases(project_id, suite_id)
        
        print(f"\nTotal de casos: {len(all_cases)}")
        for case in all_cases[:10]:  # Mostrar primeros 10
            priority = {1: 'Baja', 2: 'Media', 3: 'Alta', 4: 'Crítica'}.get(
                case.get('priority_id'), 'N/A'
            )
            print(f"  • [{case['id']}] {case['title']}")
            print(f"    Prioridad: {priority} | Estimación: {case.get('estimate', 'N/A')}")
        
        # 5. Actualizar un caso de prueba
        if casos_creados:
            print(f"\n📝 Actualizando caso de prueba...")
            primer_caso = casos_creados[0]
            
            updated = manager.update_case(
                case_id=primer_caso['id'],
                priority_id=TestRailConfig.PRIORITY_CRITICAL,
                custom_preconds="ACTUALIZADO: Usuario válido en el sistema con permisos activos"
            )
            
            print(f"  ✓ Caso actualizado: {updated['title']}")
            print(f"    Nueva prioridad: Crítica")
        
        # 6. Obtener detalles de un caso específico
        if all_cases:
            print(f"\n🔍 Obteniendo detalles de un caso específico...")
            case_detail = manager.get_case(all_cases[0]['id'])
            
            print(f"\nDetalle del caso: {case_detail['title']}")
            print(f"  ID: {case_detail['id']}")
            print(f"  Tipo: {case_detail.get('type_id')}")
            print(f"  Prioridad: {case_detail.get('priority_id')}")
            print(f"  Creado: {case_detail.get('created_on')}")
            print(f"  Actualizado: {case_detail.get('updated_on')}")
        
        print("\n✅ Ejemplo completado exitosamente!")
        print(f"\n💡 TIP: Visita TestRail para ver los casos creados:")
        print(f"   {TestRailConfig.BASE_URL}/index.php?/suites/view/{suite_id}")
        
    except Exception as e:
        print(f"\n❌ Error durante la ejecución: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    gestionar_casos_de_prueba()
