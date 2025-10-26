from selenium_stealth import stealth
from selenium import webdriver

USER_AGENT = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/141.0.0.0 Safari/537.36"

def get_webdriver() -> webdriver.Chrome:
    """
    Obtiene una instancia de WebDriver de Chrome con configuraciones de privacidad y ocultación.

    :return: Instancia de WebDriver de Chrome configurada.
    """
    options = webdriver.ChromeOptions()
    # Las siguientes opciones son básicamente para ocultar el WebDriver de cara a la web
    options.add_argument("start-maximized")  # Modifica la resolución por defecto del ChromeDriver
    # Ocultamos propiedades JavaScript del navegador que nos identifican como un bot
    options.add_experimental_option("excludeSwitches", ["enable-automation"])
    options.add_experimental_option('useAutomationExtension', False)
    options.add_argument("--disable-blink-features=AutomationControlled")

    options.add_argument(f'user-agent={USER_AGENT}')  # Modificamos el User Agent del navegador
    driver = webdriver.Chrome(options=options)  # Creamos el webdriver

    # Selenium Stealth para aplicar capa extra de invisibilidad
    # https://pypi.org/project/selenium-stealth/
    stealth(driver,
            languages=["es-ES"],
            vendor="Google Inc.",
            platform="Win32",
            webgl_vendor="Intel Inc.",
            renderer="Intel Iris OpenGL Engine",
            fix_hairline=True,
            )

    return driver
