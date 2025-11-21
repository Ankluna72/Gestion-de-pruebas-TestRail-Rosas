# 🚀 TestRail Manager - Herramienta de Gestión de Pruebas

![Python](https://img.shields.io/badge/Python-3.7%2B-blue)
![TestRail](https://img.shields.io/badge/TestRail-API%20v2-green)
![License](https://img.shields.io/badge/License-MIT-yellow)


## 🙍🏻‍♂️ Integrante

**Jefferson Rosas Chambilla**

---

**TestRail Manager** es una herramienta completa y fácil de usar para gestionar pruebas en TestRail mediante su API. Permite automatizar la creación de casos de prueba, ejecutar test runs, reportar resultados y generar métricas de manera programática.

---

## 📋 Tabla de Contenidos

- [Características](#-características)
- [Requisitos](#-requisitos)
- [Instalación](#-instalación)
- [Configuración](#️-configuración)
- [Guía de Uso](#-guía-de-uso)
  - [Inicialización](#1-inicialización)
  - [Gestión de Proyectos](#2-gestión-de-proyectos)
  - [Gestión de Casos de Prueba](#3-gestión-de-casos-de-prueba)
  - [Ejecución de Test Runs](#4-ejecución-de-test-runs)
  - [Reporte de Resultados](#5-reporte-de-resultados)
  - [Métricas y Reportes](#6-métricas-y-reportes)
- [Ejemplos Prácticos](#-ejemplos-prácticos)
- [Integración con Frameworks](#-integración-con-frameworks)
- [API Reference](#-api-reference)
- [Contribución](#-contribución)
- [Licencia](#-licencia)

---

## ✨ Características

### 🎯 Funcionalidades Principales

- ✅ **Gestión Completa de Proyectos**: Crear, listar y obtener información de proyectos
- ✅ **Suites y Secciones**: Organizar casos de prueba en suites y secciones
- ✅ **Casos de Prueba**: Crear, actualizar, eliminar y consultar casos de prueba
- ✅ **Test Runs**: Crear y gestionar ejecuciones de pruebas
- ✅ **Resultados**: Reportar resultados de pruebas individuales o en lote
- ✅ **Métricas**: Generar estadísticas y reportes de ejecución
- ✅ **Integración con pytest**: Plugin para reportar automáticamente resultados
- ✅ **Manejo de Errores**: Gestión robusta de errores de la API

### 🔧 Ventajas

- 🚀 **Fácil de usar**: API intuitiva y bien documentada
- 📦 **Sin dependencias pesadas**: Solo requiere `requests` y `python-dotenv`
- 🔌 **Integrable**: Se integra fácilmente con frameworks de testing
- 📊 **Reportes**: Genera reportes detallados de ejecución
- 🛡️ **Seguro**: Manejo seguro de credenciales mediante variables de entorno

---

## 📦 Requisitos

- **Python**: 3.7 o superior
- **TestRail**: Cuenta activa con acceso a la API
- **Dependencias**:
  - `requests` >= 2.25.0
  - `python-dotenv` >= 0.19.0
  - `pytest` >= 6.0.0 (opcional, para integración)

---

## 🔧 Instalación

### 1. Clonar el Repositorio

```bash
git clone https://github.com/tu-usuario/testrail-manager.git
cd testrail-manager
```

### 2. Crear Entorno Virtual (Recomendado)

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

### 3. Instalar Dependencias

```bash
pip install -r requirements.txt
```

---

## ⚙️ Configuración

### 1. Obtener API Key de TestRail

1. Inicia sesión en tu instancia de TestRail
2. Ve a **Mi Configuración** (My Settings)
3. En la pestaña **API Keys**, genera una nueva clave
4. Copia la clave generada

### 2. Configurar Variables de Entorno

Crea un archivo `.env` en la raíz del proyecto:

```bash
# .env
TESTRAIL_URL=https://tu-empresa.testrail.io
TESTRAIL_USERNAME=tu-email@ejemplo.com
TESTRAIL_API_KEY=tu-api-key-aqui
```

**⚠️ IMPORTANTE**: Nunca compartas tu API Key ni la incluyas en el control de versiones.

### 3. Verificar Configuración

```python
from config import TestRailConfig

TestRailConfig.print_config()
```

---

## 📖 Guía de Uso

### 1. Inicialización

```python
from testrail_manager import TestRailManager
from config import TestRailConfig

# Crear instancia del manager
manager = TestRailManager(
    base_url=TestRailConfig.BASE_URL,
    username=TestRailConfig.USERNAME,
    api_key=TestRailConfig.API_KEY
)
```

### 2. Gestión de Proyectos

#### Listar Proyectos

```python
# Obtener todos los proyectos
projects = manager.get_projects()

for project in projects:
    print(f"ID: {project['id']}, Nombre: {project['name']}")
```

#### Obtener Proyecto Específico

```python
# Obtener información de un proyecto
project = manager.get_project(project_id=1)
print(f"Proyecto: {project['name']}")
print(f"Descripción: {project.get('announcement', 'N/A')}")
```

#### Crear Proyecto

```python
# Crear nuevo proyecto
new_project = manager.create_project(
    name="Mi Nuevo Proyecto",
    announcement="Proyecto de pruebas automatizadas",
    show_announcement=True
)
print(f"Proyecto creado con ID: {new_project['id']}")
```

### 3. Gestión de Casos de Prueba

#### Crear Suite

```python
# Crear suite de pruebas
suite = manager.create_suite(
    project_id=1,
    name="Suite de Pruebas de Login",
    description="Casos de prueba del módulo de autenticación"
)
```

#### Crear Sección

```python
# Crear sección dentro de una suite
section = manager.create_section(
    project_id=1,
    suite_id=suite['id'],
    name="Casos Positivos",
    description="Casos de prueba con flujo exitoso"
)
```

#### Crear Caso de Prueba

```python
# Crear caso de prueba completo
case = manager.create_case(
    section_id=section['id'],
    title="Login exitoso con credenciales válidas",
    template_id=1,  # Test Case (Steps)
    type_id=TestRailConfig.TYPE_FUNCTIONAL,
    priority_id=TestRailConfig.PRIORITY_HIGH,
    custom_steps=[
        {
            'content': '1. Abrir página de login',
            'expected': 'Se muestra formulario de login'
        },
        {
            'content': '2. Ingresar credenciales válidas',
            'expected': 'Las credenciales son aceptadas'
        },
        {
            'content': '3. Hacer clic en "Iniciar sesión"',
            'expected': 'Usuario es redirigido al dashboard'
        }
    ],
    custom_preconds='Usuario registrado en el sistema',
    estimate='2m'
)

print(f"Caso creado con ID: {case['id']}")
```

#### Actualizar Caso de Prueba

```python
# Actualizar un caso existente
updated_case = manager.update_case(
    case_id=case['id'],
    priority_id=TestRailConfig.PRIORITY_CRITICAL,
    custom_preconds="Usuario con permisos de administrador"
)
```

#### Listar Casos de Prueba

```python
# Obtener todos los casos de una suite
cases = manager.get_cases(project_id=1, suite_id=suite['id'])

for case in cases:
    print(f"[{case['id']}] {case['title']}")
```

### 4. Ejecución de Test Runs

#### Crear Test Run

```python
from datetime import datetime

# Crear un test run con todos los casos
run = manager.create_run(
    project_id=1,
    suite_id=suite['id'],
    name=f"Test Run - {datetime.now().strftime('%Y-%m-%d %H:%M')}",
    description="Ejecución automatizada de pruebas",
    include_all=True  # Incluir todos los casos de la suite
)

print(f"Test Run creado con ID: {run['id']}")
```

#### Crear Test Run con Casos Específicos

```python
# Crear run solo con casos seleccionados
run = manager.create_run(
    project_id=1,
    suite_id=suite['id'],
    name="Test Run - Casos Críticos",
    description="Solo casos de prioridad crítica",
    include_all=False,
    case_ids=[1, 2, 5, 8]  # IDs de los casos a incluir
)
```

#### Obtener Tests de un Run

```python
# Obtener las pruebas de un test run
tests = manager.get_tests(run_id=run['id'])

for test in tests:
    print(f"Test ID: {test['id']}, Case ID: {test['case_id']}")
    print(f"Título: {test['title']}")
    print(f"Estado: {test.get('status_id', 'Sin ejecutar')}")
```

### 5. Reporte de Resultados

#### Agregar Resultado Individual

```python
# Reportar resultado de una prueba exitosa
result = manager.add_result(
    test_id=test['id'],
    status_id=TestRailConfig.STATUS_PASSED,
    comment="✓ Prueba ejecutada exitosamente. Todos los pasos pasaron.",
    elapsed="2m 30s",
    version="v1.2.3"
)
```

#### Reportar Resultado con Fallo

```python
# Reportar prueba fallida
result = manager.add_result(
    test_id=test['id'],
    status_id=TestRailConfig.STATUS_FAILED,
    comment="""✗ Prueba falló en el paso 3
    
Error: Expected 'Dashboard', but got 'Login page'
Stack trace: AssertionError at line 42""",
    elapsed="1m 15s",
    defects="BUG-123, BUG-124"
)
```

#### Agregar Resultado por Case ID

```python
# Reportar resultado directamente con case_id
result = manager.add_result_for_case(
    run_id=run['id'],
    case_id=case['id'],
    status_id=TestRailConfig.STATUS_PASSED,
    comment="Prueba ejecutada correctamente",
    elapsed="1m"
)
```

#### Agregar Múltiples Resultados

```python
# Reportar múltiples resultados en una sola llamada
results = [
    {
        'test_id': test1['id'],
        'status_id': TestRailConfig.STATUS_PASSED,
        'comment': 'Test 1 passed',
        'elapsed': '30s'
    },
    {
        'test_id': test2['id'],
        'status_id': TestRailConfig.STATUS_FAILED,
        'comment': 'Test 2 failed',
        'elapsed': '45s'
    }
]

manager.add_results(run_id=run['id'], results=results)
```

#### Agregar Múltiples Resultados por Case ID

```python
# Útil cuando conoces los case_ids pero no los test_ids
results_by_case = [
    {
        'case_id': 1,
        'status_id': TestRailConfig.STATUS_PASSED,
        'comment': 'Login test passed'
    },
    {
        'case_id': 2,
        'status_id': TestRailConfig.STATUS_PASSED,
        'comment': 'Logout test passed'
    }
]

manager.add_results_for_cases(run_id=run['id'], results=results_by_case)
```

### 6. Métricas y Reportes

#### Obtener Estadísticas de un Run

```python
# Obtener estadísticas detalladas
stats = manager.get_run_statistics(run_id=run['id'])

print(f"Total de pruebas: {stats['total_tests']}")
print(f"Pasadas: {stats['passed']}")
print(f"Fallidas: {stats['failed']}")
print(f"Bloqueadas: {stats['blocked']}")
print(f"Sin probar: {stats['untested']}")
print(f"Tasa de éxito: {stats['pass_rate']:.2f}%")
```

#### Generar Reporte Detallado

```python
# Generar reporte en texto
report = manager.generate_run_report(
    run_id=run['id'],
    output_file='test_run_report.txt'
)

print(report)
```

#### Cerrar Test Run

```python
# Cerrar un test run cuando todas las pruebas estén completas
closed_run = manager.close_run(run_id=run['id'])
print(f"Test Run cerrado: {closed_run['name']}")
```

---

## 💡 Ejemplos Prácticos

El repositorio incluye varios ejemplos completos en la carpeta `examples/`:

### Ejemplo 1: Uso Básico

Demuestra operaciones fundamentales con TestRail.

```bash
python examples/example_basic.py
```

**Qué hace:**
- Lista proyectos disponibles
- Obtiene suites y casos de prueba
- Muestra estados y prioridades disponibles

### Ejemplo 2: Crear y Ejecutar Test Run

Crea un test run completo y reporta resultados.

```bash
python examples/example_create_test_run.py
```

**Qué hace:**
- Crea un nuevo test run
- Simula la ejecución de pruebas
- Reporta resultados (pasados y fallidos)
- Genera estadísticas y reporte

### Ejemplo 3: Gestión de Casos de Prueba

Demuestra la gestión completa de casos de prueba.

```bash
python examples/example_manage_cases.py
```

**Qué hace:**
- Crea suites y secciones
- Crea múltiples casos de prueba con pasos detallados
- Actualiza casos existentes
- Lista y muestra detalles de casos

### Ejemplo 4: Integración con pytest

Muestra cómo integrar TestRail con pytest para reporte automático.

```bash
python examples/example_integration_pytest.py
```

**Qué hace:**
- Configura pytest para reportar a TestRail
- Define tests que se reportan automáticamente
- Genera métricas al finalizar la ejecución
- Usa markers personalizados para mapear tests a casos

---

## 🔌 Integración con Frameworks

### Integración con pytest

#### Instalación

```bash
pip install pytest
```

#### Configuración Básica

```python
import pytest
from testrail_manager import TestRailManager
from config import TestRailConfig

# Configurar en conftest.py
@pytest.fixture(scope="session")
def testrail():
    return TestRailManager(
        base_url=TestRailConfig.BASE_URL,
        username=TestRailConfig.USERNAME,
        api_key=TestRailConfig.API_KEY
    )

# Usar en tests
def test_login(testrail):
    # Tu lógica de test
    result = perform_login()
    
    # Reportar a TestRail
    testrail.add_result_for_case(
        run_id=123,
        case_id=456,
        status_id=1 if result else 5,
        comment="Test ejecutado"
    )
```

#### Plugin Automático

Ver `examples/example_integration_pytest.py` para un ejemplo completo de integración automática.

### Integración con unittest

```python
import unittest
from testrail_manager import TestRailManager
from config import TestRailConfig

class TestLogin(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.testrail = TestRailManager(
            base_url=TestRailConfig.BASE_URL,
            username=TestRailConfig.USERNAME,
            api_key=TestRailConfig.API_KEY
        )
        cls.run_id = 123  # ID del test run
    
    def test_login_success(self):
        # Tu test aquí
        result = True
        
        # Reportar a TestRail
        self.testrail.add_result_for_case(
            run_id=self.run_id,
            case_id=1,
            status_id=1 if result else 5,
            comment="Test de login exitoso"
        )
        
        self.assertTrue(result)
```

### Integración con Selenium

```python
from selenium import webdriver
from testrail_manager import TestRailManager
from config import TestRailConfig
import time

# Inicializar
manager = TestRailManager(
    base_url=TestRailConfig.BASE_URL,
    username=TestRailConfig.USERNAME,
    api_key=TestRailConfig.API_KEY
)

driver = webdriver.Chrome()
run_id = 123

try:
    # Ejecutar prueba
    start_time = time.time()
    driver.get("https://ejemplo.com/login")
    
    # ... lógica de prueba ...
    
    # Si pasa
    elapsed = f"{int(time.time() - start_time)}s"
    manager.add_result_for_case(
        run_id=run_id,
        case_id=1,
        status_id=TestRailConfig.STATUS_PASSED,
        comment="Login automation passed",
        elapsed=elapsed
    )
    
except Exception as e:
    # Si falla
    manager.add_result_for_case(
        run_id=run_id,
        case_id=1,
        status_id=TestRailConfig.STATUS_FAILED,
        comment=f"Error: {str(e)}"
    )
    
finally:
    driver.quit()
```

---

## 📚 API Reference

### TestRailManager

#### Constructor

```python
TestRailManager(base_url: str, username: str, api_key: str)
```

### Métodos de Proyectos

| Método | Descripción | Retorno |
|--------|-------------|---------|
| `get_projects()` | Obtiene todos los proyectos | `List[Dict]` |
| `get_project(project_id)` | Obtiene un proyecto específico | `Dict` |
| `create_project(name, announcement, show_announcement)` | Crea un proyecto | `Dict` |

### Métodos de Suites

| Método | Descripción | Retorno |
|--------|-------------|---------|
| `get_suites(project_id)` | Obtiene suites de un proyecto | `List[Dict]` |
| `create_suite(project_id, name, description)` | Crea una suite | `Dict` |

### Métodos de Secciones

| Método | Descripción | Retorno |
|--------|-------------|---------|
| `get_sections(project_id, suite_id)` | Obtiene secciones | `List[Dict]` |
| `create_section(project_id, suite_id, name, description)` | Crea una sección | `Dict` |

### Métodos de Casos de Prueba

| Método | Descripción | Retorno |
|--------|-------------|---------|
| `get_cases(project_id, suite_id)` | Obtiene casos de prueba | `List[Dict]` |
| `get_case(case_id)` | Obtiene un caso específico | `Dict` |
| `create_case(section_id, title, **kwargs)` | Crea un caso de prueba | `Dict` |
| `update_case(case_id, **kwargs)` | Actualiza un caso | `Dict` |
| `delete_case(case_id)` | Elimina un caso | `None` |

### Métodos de Test Runs

| Método | Descripción | Retorno |
|--------|-------------|---------|
| `get_runs(project_id)` | Obtiene test runs | `List[Dict]` |
| `get_run(run_id)` | Obtiene un run específico | `Dict` |
| `create_run(project_id, suite_id, name, ...)` | Crea un test run | `Dict` |
| `close_run(run_id)` | Cierra un test run | `Dict` |

### Métodos de Resultados

| Método | Descripción | Retorno |
|--------|-------------|---------|
| `get_results(test_id)` | Obtiene resultados de una prueba | `List[Dict]` |
| `add_result(test_id, status_id, ...)` | Agrega un resultado | `Dict` |
| `add_result_for_case(run_id, case_id, ...)` | Agrega resultado por case_id | `Dict` |
| `add_results(run_id, results)` | Agrega múltiples resultados | `List[Dict]` |
| `add_results_for_cases(run_id, results)` | Agrega múltiples por case_id | `List[Dict]` |

### Métodos de Utilidades

| Método | Descripción | Retorno |
|--------|-------------|---------|
| `get_statuses()` | Obtiene estados disponibles | `List[Dict]` |
| `get_case_types()` | Obtiene tipos de casos | `List[Dict]` |
| `get_priorities()` | Obtiene prioridades | `List[Dict]` |
| `get_run_statistics(run_id)` | Obtiene estadísticas | `Dict` |
| `generate_run_report(run_id, output_file)` | Genera reporte | `str` |

### Estados Predefinidos (TestRailConfig)

```python
STATUS_PASSED = 1      # Prueba pasada
STATUS_BLOCKED = 2     # Prueba bloqueada
STATUS_UNTESTED = 3    # Sin probar
STATUS_RETEST = 4      # Necesita re-prueba
STATUS_FAILED = 5      # Prueba fallida
```

### Prioridades Predefinidas

```python
PRIORITY_LOW = 1       # Baja
PRIORITY_MEDIUM = 2    # Media
PRIORITY_HIGH = 3      # Alta
PRIORITY_CRITICAL = 4  # Crítica
```

---

## 🏗️ Estructura del Proyecto

```
testrail-manager/
│
├── testrail_manager.py    # Clase principal TestRailManager
├── config.py              # Configuración y constantes
├── requirements.txt       # Dependencias del proyecto
├── .env.example          # Ejemplo de variables de entorno
├── README.md             # Este archivo
│
├── examples/             # Ejemplos prácticos
│   ├── example_basic.py
│   ├── example_create_test_run.py
│   ├── example_manage_cases.py
│   └── example_integration_pytest.py
│
└── tests/                # Tests unitarios (opcional)
    └── test_testrail_manager.py
```

---

## 🐛 Manejo de Errores

La librería incluye manejo robusto de errores:

```python
try:
    case = manager.create_case(
        section_id=999999,  # ID inexistente
        title="Test Case"
    )
except Exception as e:
    print(f"Error: {e}")
    # Salida: Error en la petición a TestRail: 404 Not Found
```

### Errores Comunes

| Error | Causa | Solución |
|-------|-------|----------|
| `401 Unauthorized` | Credenciales inválidas | Verifica tu API Key y username |
| `404 Not Found` | Recurso no existe | Verifica los IDs proporcionados |
| `400 Bad Request` | Datos inválidos | Revisa los parámetros enviados |
| `403 Forbidden` | Sin permisos | Verifica tus permisos en TestRail |

---

## 🔒 Seguridad

### Mejores Prácticas

1. **Nunca compartas tu API Key**: Usa variables de entorno
2. **Agrega .env al .gitignore**: Evita exponer credenciales
3. **Usa permisos mínimos**: Crea API Keys con permisos específicos
4. **Rota las claves regularmente**: Cambia tu API Key periódicamente

### Ejemplo .gitignore

```gitignore
# Variables de entorno
.env
.env.local

# Reportes generados
*.txt
test_run_report_*

# Python
__pycache__/
*.py[cod]
*$py.class
venv/
```

---

## 🧪 Tests

Para ejecutar los tests del proyecto:

```bash
# Instalar pytest si no lo tienes
pip install pytest

# Ejecutar tests
pytest tests/ -v

# Ejecutar con cobertura
pytest tests/ --cov=testrail_manager
```

---

## 📝 Roadmap

- [ ] Soporte para attachments en resultados
- [ ] Integración con CI/CD (GitHub Actions, Jenkins)
- [ ] Dashboard web para visualizar métricas
- [ ] Exportación de reportes a PDF/Excel
- [ ] CLI tool para operaciones comunes
- [ ] Soporte para custom fields personalizados

---

## 🤝 Contribución

¡Las contribuciones son bienvenidas! Para contribuir:

1. Fork el repositorio
2. Crea una rama para tu feature (`git checkout -b feature/nueva-funcionalidad`)
3. Commit tus cambios (`git commit -am 'Agrega nueva funcionalidad'`)
4. Push a la rama (`git push origin feature/nueva-funcionalidad`)
5. Abre un Pull Request

### Guías de Contribución

- Sigue PEP 8 para estilo de código Python
- Agrega docstrings a todas las funciones públicas
- Incluye tests para nuevas funcionalidades
- Actualiza el README si es necesario

---

## 📄 Licencia

Este proyecto está licenciado bajo la Licencia MIT - ver el archivo [LICENSE](LICENSE) para más detalles.

---

## 👥 Autores

- **Tu Nombre** - *Desarrollo inicial* - [@tu-usuario](https://github.com/tu-usuario)

---

## 🙏 Agradecimientos

- [TestRail API Documentation](https://www.gurock.com/testrail/docs/api)
- Comunidad de Python
- Contribuidores del proyecto

---

## 📞 Soporte

Si tienes preguntas o necesitas ayuda:

- 📧 Email: tu-email@ejemplo.com
- 🐛 Issues: [GitHub Issues](https://github.com/tu-usuario/testrail-manager/issues)
- 📖 Documentación: [Wiki del proyecto](https://github.com/tu-usuario/testrail-manager/wiki)

---

## 🌟 ¿Te gustó el proyecto?

Si este proyecto te ha sido útil, considera:

- ⭐ Darle una estrella en GitHub
- 🔄 Compartirlo con otros
- 🐛 Reportar bugs o sugerir mejoras
- 🤝 Contribuir con código

---

**Desarrollado con ❤️ para la comunidad de QA**
