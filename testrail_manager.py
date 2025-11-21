"""
TestRail Manager - Herramienta de Gestión de Pruebas
Permite la integración con TestRail para gestionar casos de prueba,
ejecutar pruebas y generar reportes automáticamente.
"""

import requests
import json
from typing import Dict, List, Optional, Any
from datetime import datetime


class TestRailManager:
    """Clase principal para gestionar la integración con TestRail"""
    
    def __init__(self, base_url: str, username: str, api_key: str):
        """
        Inicializa la conexión con TestRail
        
        Args:
            base_url: URL base de TestRail (ej: https://tu-empresa.testrail.io)
            username: Email del usuario de TestRail
            api_key: API Key generada en TestRail
        """
        self.base_url = base_url.rstrip('/')
        self.username = username
        self.api_key = api_key
        self.session = requests.Session()
        self.session.auth = (username, api_key)
        self.session.headers.update({
            'Content-Type': 'application/json'
        })
    
    def _send_request(self, method: str, endpoint: str, data: Optional[Dict] = None) -> Any:
        """
        Envía una petición a la API de TestRail
        
        Args:
            method: Método HTTP (GET, POST, etc.)
            endpoint: Endpoint de la API
            data: Datos a enviar (opcional)
            
        Returns:
            Respuesta de la API
        """
        url = f"{self.base_url}/index.php?/api/v2/{endpoint}"
        
        try:
            if method == 'GET':
                response = self.session.get(url)
            elif method == 'POST':
                response = self.session.post(url, json=data)
            elif method == 'PUT':
                response = self.session.put(url, json=data)
            elif method == 'DELETE':
                response = self.session.delete(url)
            else:
                raise ValueError(f"Método HTTP no soportado: {method}")
            
            response.raise_for_status()
            
            if response.content:
                return response.json()
            return None
            
        except requests.exceptions.RequestException as e:
            print(f"Error en la petición a TestRail: {e}")
            if hasattr(e.response, 'text'):
                print(f"Respuesta del servidor: {e.response.text}")
            raise
    
    # ==================== PROYECTOS ====================
    
    def get_projects(self) -> List[Dict]:
        """
        Obtiene la lista de todos los proyectos
        
        Returns:
            Lista de proyectos
        """
        return self._send_request('GET', 'get_projects')
    
    def get_project(self, project_id: int) -> Dict:
        """
        Obtiene información de un proyecto específico
        
        Args:
            project_id: ID del proyecto
            
        Returns:
            Información del proyecto
        """
        return self._send_request('GET', f'get_project/{project_id}')
    
    def create_project(self, name: str, announcement: str = "", 
                      show_announcement: bool = True) -> Dict:
        """
        Crea un nuevo proyecto
        
        Args:
            name: Nombre del proyecto
            announcement: Anuncio del proyecto
            show_announcement: Mostrar anuncio
            
        Returns:
            Información del proyecto creado
        """
        data = {
            'name': name,
            'announcement': announcement,
            'show_announcement': show_announcement
        }
        return self._send_request('POST', 'add_project', data)
    
    # ==================== SUITES ====================
    
    def get_suites(self, project_id: int) -> List[Dict]:
        """
        Obtiene las suites de un proyecto
        
        Args:
            project_id: ID del proyecto
            
        Returns:
            Lista de suites
        """
        return self._send_request('GET', f'get_suites/{project_id}')
    
    def create_suite(self, project_id: int, name: str, description: str = "") -> Dict:
        """
        Crea una nueva suite de pruebas
        
        Args:
            project_id: ID del proyecto
            name: Nombre de la suite
            description: Descripción de la suite
            
        Returns:
            Información de la suite creada
        """
        data = {
            'name': name,
            'description': description
        }
        return self._send_request('POST', f'add_suite/{project_id}', data)
    
    # ==================== CASOS DE PRUEBA ====================
    
    def get_cases(self, project_id: int, suite_id: Optional[int] = None) -> List[Dict]:
        """
        Obtiene los casos de prueba de un proyecto
        
        Args:
            project_id: ID del proyecto
            suite_id: ID de la suite (opcional)
            
        Returns:
            Lista de casos de prueba
        """
        endpoint = f'get_cases/{project_id}'
        if suite_id:
            endpoint += f'&suite_id={suite_id}'
        return self._send_request('GET', endpoint)
    
    def get_case(self, case_id: int) -> Dict:
        """
        Obtiene información de un caso de prueba específico
        
        Args:
            case_id: ID del caso de prueba
            
        Returns:
            Información del caso de prueba
        """
        return self._send_request('GET', f'get_case/{case_id}')
    
    def create_case(self, section_id: int, title: str, **kwargs) -> Dict:
        """
        Crea un nuevo caso de prueba
        
        Args:
            section_id: ID de la sección
            title: Título del caso de prueba
            **kwargs: Campos adicionales (priority_id, type_id, custom_fields, etc.)
            
        Returns:
            Información del caso creado
        """
        data = {'title': title}
        data.update(kwargs)
        return self._send_request('POST', f'add_case/{section_id}', data)
    
    def update_case(self, case_id: int, **kwargs) -> Dict:
        """
        Actualiza un caso de prueba existente
        
        Args:
            case_id: ID del caso de prueba
            **kwargs: Campos a actualizar
            
        Returns:
            Información del caso actualizado
        """
        return self._send_request('POST', f'update_case/{case_id}', kwargs)
    
    def delete_case(self, case_id: int) -> None:
        """
        Elimina un caso de prueba
        
        Args:
            case_id: ID del caso de prueba
        """
        self._send_request('POST', f'delete_case/{case_id}')
    
    # ==================== SECCIONES ====================
    
    def get_sections(self, project_id: int, suite_id: Optional[int] = None) -> List[Dict]:
        """
        Obtiene las secciones de un proyecto
        
        Args:
            project_id: ID del proyecto
            suite_id: ID de la suite (opcional)
            
        Returns:
            Lista de secciones
        """
        endpoint = f'get_sections/{project_id}'
        if suite_id:
            endpoint += f'&suite_id={suite_id}'
        return self._send_request('GET', endpoint)
    
    def create_section(self, project_id: int, suite_id: int, 
                      name: str, description: str = "") -> Dict:
        """
        Crea una nueva sección
        
        Args:
            project_id: ID del proyecto
            suite_id: ID de la suite
            name: Nombre de la sección
            description: Descripción
            
        Returns:
            Información de la sección creada
        """
        data = {
            'suite_id': suite_id,
            'name': name,
            'description': description
        }
        return self._send_request('POST', f'add_section/{project_id}', data)
    
    # ==================== TEST RUNS ====================
    
    def get_runs(self, project_id: int) -> List[Dict]:
        """
        Obtiene los test runs de un proyecto
        
        Args:
            project_id: ID del proyecto
            
        Returns:
            Lista de test runs
        """
        return self._send_request('GET', f'get_runs/{project_id}')
    
    def get_run(self, run_id: int) -> Dict:
        """
        Obtiene información de un test run específico
        
        Args:
            run_id: ID del test run
            
        Returns:
            Información del test run
        """
        return self._send_request('GET', f'get_run/{run_id}')
    
    def create_run(self, project_id: int, suite_id: int, name: str, 
                   description: str = "", case_ids: Optional[List[int]] = None,
                   include_all: bool = True) -> Dict:
        """
        Crea un nuevo test run
        
        Args:
            project_id: ID del proyecto
            suite_id: ID de la suite
            name: Nombre del test run
            description: Descripción
            case_ids: Lista de IDs de casos a incluir
            include_all: Incluir todos los casos de la suite
            
        Returns:
            Información del test run creado
        """
        data = {
            'suite_id': suite_id,
            'name': name,
            'description': description,
            'include_all': include_all
        }
        if case_ids and not include_all:
            data['case_ids'] = case_ids
        
        return self._send_request('POST', f'add_run/{project_id}', data)
    
    def close_run(self, run_id: int) -> Dict:
        """
        Cierra un test run
        
        Args:
            run_id: ID del test run
            
        Returns:
            Información del test run cerrado
        """
        return self._send_request('POST', f'close_run/{run_id}')
    
    # ==================== RESULTADOS DE PRUEBAS ====================
    
    def get_results(self, test_id: int) -> List[Dict]:
        """
        Obtiene los resultados de una prueba
        
        Args:
            test_id: ID de la prueba
            
        Returns:
            Lista de resultados
        """
        return self._send_request('GET', f'get_results/{test_id}')
    
    def add_result(self, test_id: int, status_id: int, 
                   comment: str = "", elapsed: str = "",
                   defects: str = "", version: str = "") -> Dict:
        """
        Agrega un resultado a una prueba
        
        Args:
            test_id: ID de la prueba
            status_id: ID del estado (1=Passed, 2=Blocked, 3=Untested, 4=Retest, 5=Failed)
            comment: Comentario del resultado
            elapsed: Tiempo transcurrido (ej: "1m", "2h 30m")
            defects: IDs de defectos relacionados
            version: Versión probada
            
        Returns:
            Información del resultado agregado
        """
        data = {
            'status_id': status_id,
            'comment': comment
        }
        if elapsed:
            data['elapsed'] = elapsed
        if defects:
            data['defects'] = defects
        if version:
            data['version'] = version
            
        return self._send_request('POST', f'add_result/{test_id}', data)
    
    def add_result_for_case(self, run_id: int, case_id: int, 
                           status_id: int, comment: str = "",
                           elapsed: str = "", defects: str = "",
                           version: str = "") -> Dict:
        """
        Agrega un resultado para un caso específico en un run
        
        Args:
            run_id: ID del test run
            case_id: ID del caso de prueba
            status_id: ID del estado (1=Passed, 2=Blocked, 3=Untested, 4=Retest, 5=Failed)
            comment: Comentario del resultado
            elapsed: Tiempo transcurrido
            defects: IDs de defectos relacionados
            version: Versión probada
            
        Returns:
            Información del resultado agregado
        """
        data = {
            'status_id': status_id,
            'comment': comment
        }
        if elapsed:
            data['elapsed'] = elapsed
        if defects:
            data['defects'] = defects
        if version:
            data['version'] = version
            
        return self._send_request('POST', f'add_result_for_case/{run_id}/{case_id}', data)
    
    def add_results(self, run_id: int, results: List[Dict]) -> List[Dict]:
        """
        Agrega múltiples resultados a un test run
        
        Args:
            run_id: ID del test run
            results: Lista de resultados a agregar
            
        Returns:
            Lista de resultados agregados
        """
        data = {'results': results}
        return self._send_request('POST', f'add_results/{run_id}', data)
    
    def add_results_for_cases(self, run_id: int, results: List[Dict]) -> List[Dict]:
        """
        Agrega múltiples resultados por case_id a un test run
        
        Args:
            run_id: ID del test run
            results: Lista de resultados con case_id
            
        Returns:
            Lista de resultados agregados
        """
        data = {'results': results}
        return self._send_request('POST', f'add_results_for_cases/{run_id}', data)
    
    # ==================== TESTS ====================
    
    def get_tests(self, run_id: int) -> List[Dict]:
        """
        Obtiene las pruebas de un test run
        
        Args:
            run_id: ID del test run
            
        Returns:
            Lista de pruebas
        """
        return self._send_request('GET', f'get_tests/{run_id}')
    
    # ==================== UTILIDADES ====================
    
    def get_statuses(self) -> List[Dict]:
        """
        Obtiene los estados disponibles
        
        Returns:
            Lista de estados
        """
        return self._send_request('GET', 'get_statuses')
    
    def get_case_types(self) -> List[Dict]:
        """
        Obtiene los tipos de casos disponibles
        
        Returns:
            Lista de tipos de casos
        """
        return self._send_request('GET', 'get_case_types')
    
    def get_priorities(self) -> List[Dict]:
        """
        Obtiene las prioridades disponibles
        
        Returns:
            Lista de prioridades
        """
        return self._send_request('GET', 'get_priorities')
    
    # ==================== REPORTES Y MÉTRICAS ====================
    
    def get_run_statistics(self, run_id: int) -> Dict:
        """
        Obtiene estadísticas de un test run
        
        Args:
            run_id: ID del test run
            
        Returns:
            Estadísticas del test run
        """
        run = self.get_run(run_id)
        tests = self.get_tests(run_id)
        
        stats = {
            'run_id': run_id,
            'name': run.get('name'),
            'total_tests': len(tests),
            'passed': sum(1 for t in tests if t.get('status_id') == 1),
            'failed': sum(1 for t in tests if t.get('status_id') == 5),
            'blocked': sum(1 for t in tests if t.get('status_id') == 2),
            'retest': sum(1 for t in tests if t.get('status_id') == 4),
            'untested': sum(1 for t in tests if t.get('status_id') in [None, 3]),
        }
        
        if stats['total_tests'] > 0:
            stats['pass_rate'] = (stats['passed'] / stats['total_tests']) * 100
        else:
            stats['pass_rate'] = 0
            
        return stats
    
    def generate_run_report(self, run_id: int, output_file: str = None) -> str:
        """
        Genera un reporte detallado de un test run
        
        Args:
            run_id: ID del test run
            output_file: Archivo de salida (opcional)
            
        Returns:
            Reporte en formato texto
        """
        stats = self.get_run_statistics(run_id)
        
        report = f"""
{'='*60}
REPORTE DE TEST RUN - {stats['name']}
{'='*60}

Run ID: {stats['run_id']}
Fecha: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

RESUMEN DE PRUEBAS:
{'='*60}
Total de pruebas:    {stats['total_tests']}
Pasadas:             {stats['passed']} ({stats['pass_rate']:.2f}%)
Fallidas:            {stats['failed']}
Bloqueadas:          {stats['blocked']}
Para re-probar:      {stats['retest']}
Sin probar:          {stats['untested']}

"""
        
        if output_file:
            with open(output_file, 'w', encoding='utf-8') as f:
                f.write(report)
            print(f"Reporte guardado en: {output_file}")
        
        return report
