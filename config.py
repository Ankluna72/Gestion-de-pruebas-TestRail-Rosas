"""
Configuración para TestRail Manager
"""

import os
from dotenv import load_dotenv

# Cargar variables de entorno desde .env
load_dotenv()


class TestRailConfig:
    """Clase para manejar la configuración de TestRail"""
    
    # Configuración de conexión
    BASE_URL = os.getenv('TESTRAIL_URL', 'https://tu-empresa.testrail.io')
    USERNAME = os.getenv('TESTRAIL_USERNAME', 'tu-email@ejemplo.com')
    API_KEY = os.getenv('TESTRAIL_API_KEY', 'tu-api-key')
    
    # IDs de estado predefinidos en TestRail
    STATUS_PASSED = 1
    STATUS_BLOCKED = 2
    STATUS_UNTESTED = 3
    STATUS_RETEST = 4
    STATUS_FAILED = 5
    
    # Mapeo de nombres de estado a IDs
    STATUS_MAP = {
        'passed': STATUS_PASSED,
        'blocked': STATUS_BLOCKED,
        'untested': STATUS_UNTESTED,
        'retest': STATUS_RETEST,
        'failed': STATUS_FAILED
    }
    
    # Prioridades por defecto (IDs estándar de TestRail)
    PRIORITY_LOW = 1
    PRIORITY_MEDIUM = 2
    PRIORITY_HIGH = 3
    PRIORITY_CRITICAL = 4
    
    # Tipos de casos por defecto
    TYPE_ACCEPTANCE = 1
    TYPE_ACCESSIBILITY = 2
    TYPE_AUTOMATED = 3
    TYPE_COMPATIBILITY = 4
    TYPE_DESTRUCTIVE = 5
    TYPE_FUNCTIONAL = 6
    TYPE_OTHER = 7
    TYPE_PERFORMANCE = 8
    TYPE_REGRESSION = 9
    TYPE_SECURITY = 10
    TYPE_SMOKE = 11
    TYPE_USABILITY = 12
    
    @classmethod
    def get_status_id(cls, status_name: str) -> int:
        """
        Obtiene el ID de un estado por su nombre
        
        Args:
            status_name: Nombre del estado (passed, failed, etc.)
            
        Returns:
            ID del estado
        """
        return cls.STATUS_MAP.get(status_name.lower(), cls.STATUS_UNTESTED)
    
    @classmethod
    def validate_config(cls) -> bool:
        """
        Valida que la configuración esté completa
        
        Returns:
            True si la configuración es válida
        """
        if cls.BASE_URL == 'https://tu-empresa.testrail.io':
            print("⚠️  Advertencia: URL de TestRail no configurada")
            return False
        
        if cls.USERNAME == 'tu-email@ejemplo.com':
            print("⚠️  Advertencia: Usuario de TestRail no configurado")
            return False
        
        if cls.API_KEY == 'tu-api-key':
            print("⚠️  Advertencia: API Key de TestRail no configurada")
            return False
        
        return True
    
    @classmethod
    def print_config(cls):
        """Imprime la configuración actual (ocultando datos sensibles)"""
        print("\n=== Configuración de TestRail ===")
        print(f"URL Base: {cls.BASE_URL}")
        print(f"Usuario: {cls.USERNAME}")
        print(f"API Key: {'*' * len(cls.API_KEY) if cls.API_KEY else 'No configurada'}")
        print("=" * 35 + "\n")
