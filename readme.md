# Práctica 1 - Tipología y ciclo de vida de los datos (UOC)

Proyecto de web scraping que recopila valores extremos climáticos desde la web pública de [AEMET](https://www.aemet.es/es/serviciosclimaticos/datosclimatologicos/efemerides_extremos?w=0&k=esp&datos=det)
y los exporta a un fichero CSV.

## Miembros del equipo
- Sebastián Jiménez Reyes
- Eloy Mor Polo

## Funcionalidades
- Automatiza un navegador Chrome mediante Selenium.
- Itera por observatorios, selecciona el modo anual y “todas las variables”.
- Extrae la tabla de datos por cada observatorio.
- Agrupa toda la información en un solo fichero CSV.

## Estructura del proyecto
- source/
  - main.py — Fichero principal, contiene la lógica del web scrapper (Selenium).
  - observatorio.py — Define la clase Observatorio, utilizada para almacenar los datos de cada observatorio.
  - utils.py — Utilidades para construir y exportar el dataset.
  - webdriver.py — Configuración del WebDriver de Selenium con ajustes de selenium-stealth.
- dataset/ — Contiene el dataset final en formato CSV.
- pyproject.toml, uv.lock — Configuración del proyecto (uv).
- requirements.txt — Lista de dependencias.

## Requisitos
- Python 3.10+
- Google Chrome instalado (este proyecto solo es compatible con Chrome)
- uv (opcional)

Nota: No hace falta descargar ningún webdriver, las versiones modernas de Selenium ya gestionan automáticamente el 
webdriver compatible con nuestra versión de Chrome.

## Instalación

Descargar el proyecto desde GitHub:
```bash
  git clone https://github.com/eloymor/PRACT1-TyCdVdD.git
```
Moverse al directorio del proyecto:
```bash
  cd PRACT1-TyCdVdD
```

Se recomienda utilizar un entorno virtual.
- Creación del entorno virtual
```bash
  python -m venv .venv
```
- Activación en Linux/Mac
```bash
  source .venv/bin/activate
```
- Activación en Windows
```bash
  .venv\Scripts\activate
```
- Instalar las dependencias
```bash
  pip install -r requirements.txt
```
**Opcional**: Si se dispone del gestor [UV](https://github.com/astral-sh/uv), el siguente comando crea el entorno virtual y
instala las dependencias:
```bash
  uv sync 
```

## Ejecución

Con el entorno virtual activado, ejecutar los siguientes comandos:
```bash
  cd source
  python main.py
```
No hace falta introducir ningún argumento adicional.

La primera vez que se ejecute, Selenium descargará el ChromeDriver (webdriver) compatible con nuestra versión de Chrome,
por lo que puede demorar un tiempo extra.
