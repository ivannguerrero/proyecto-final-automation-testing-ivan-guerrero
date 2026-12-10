# proyecto-final-automation-testing-ivan-guerrero

Framework de automatización de pruebas para el proyecto final integrador. Incluye pruebas de interfaz web en SauceDemo con Selenium WebDriver y Page Object Model, además de pruebas de API REST con Requests.

## Tecnologías

- Python 3.10+
- Pytest y pytest-html
- Selenium WebDriver
- Requests
- Git y GitHub Actions

## Estructura

```text
pages/                  Page Objects para login, inventario, carrito y checkout
tests/
  data/login_cases.json Datos externos para pruebas parametrizadas de login
  conftest.py           Fixtures de WebDriver y captura ante fallos
  Test_Login.py         Escenarios de login
  Test_Inventory.py     Inventario y carrito
  Test_Cart.py          Escenarios del carrito
  Test_Checkout.py      Flujo de checkout
  Test_API.py           Pruebas HTTP GET, POST y DELETE
pytest.ini              Configuración, reporte HTML y logging
requirements.txt        Dependencias del proyecto
```

## Instalación

Se requiere Python 3.10 o superior y Google Chrome. Selenium Manager administra el driver de Chrome automáticamente.

En Windows:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

En macOS/Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## Ejecución

Ejecutar toda la suite:

```bash
pytest
```

Ejecutar solamente UI o API:

```bash
pytest tests/Test_Login.py tests/Test_Inventory.py tests/Test_Cart.py tests/Test_Checkout.py
pytest tests/Test_API.py
```

Los navegadores se ejecutan en modo headless por defecto. Para ver el navegador en Windows PowerShell:

```powershell
$env:HEADLESS = "false"
pytest
```

## Reportes y logs

- `report.html`: reporte HTML auto-contenido con estado y duración de cada prueba. Las capturas de las pruebas de UI fallidas se adjuntan al reporte.
- `screenshots/`: capturas PNG de fallos, nombradas con fecha/hora y nombre de la prueba.
- `pytest.log`: registro de pasos y eventos de la ejecución.

El reporte y los logs también se generan cuando la suite termina con pruebas fallidas. Las pruebas API necesitan acceso a `jsonplaceholder.typicode.com`; las pruebas UI necesitan acceso a SauceDemo.

## Pruebas incluidas

- Login válido y credenciales inválidas, parametrizados desde JSON.
- Verificación del catálogo, alta y eliminación de un producto del carrito.
- Flujo completo de checkout, incluido el mensaje de confirmación.
- Lectura de un recurso, creación de un recurso y borrado en JSONPlaceholder, además de validación de un recurso inexistente.

## Integración continua

GitHub Actions ejecuta la suite en cada `push` y `pull_request`. El reporte HTML, el log y las capturas se publican como artefactos de la ejecución.
