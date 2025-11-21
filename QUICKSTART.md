# TestRail Manager

Herramienta completa de gestión de pruebas para TestRail con ejemplos prácticos.

## Inicio Rápido

### 1. Instalar dependencias
```bash
pip install -r requirements.txt
```

### 2. Configurar credenciales
```bash
# Copiar archivo de ejemplo
copy .env.example .env

# Editar .env con tus credenciales de TestRail
```

### 3. Verificar instalación
```bash
python quickstart.py
```

### 4. Probar ejemplos
```bash
python examples/example_basic.py
python examples/example_create_test_run.py
python examples/example_manage_cases.py
```

## Documentación Completa

Ver [README.md](README.md) para documentación detallada.

## Estructura del Proyecto

```
.
├── testrail_manager.py       # Módulo principal
├── config.py                 # Configuración
├── requirements.txt          # Dependencias
├── quickstart.py            # Script de verificación
├── examples/                # Ejemplos prácticos
│   ├── example_basic.py
│   ├── example_create_test_run.py
│   ├── example_manage_cases.py
│   └── example_integration_pytest.py
└── README.md                # Documentación completa
```

## Soporte

- 📖 Documentación: [README.md](README.md)
- 🐛 Issues: Reporta problemas en GitHub
- 📧 Contacto: tu-email@ejemplo.com
