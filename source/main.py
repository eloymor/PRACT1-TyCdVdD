import os
import time
import re
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC
import pandas as pd
from webdriver import get_webdriver
from observatorio import Observatorio
from utils import create_dataset


BASE_URL = "https://www.aemet.es/es/serviciosclimaticos/datosclimatologicos/efemerides_extremos?w=0&k=esp&datos=det"

# La utilizaremos para limpiar el nombre del fichero a guardar

def main():

    # dict que contendrá los observatorios con sus datos
    dict_observatorios = {}


    driver = get_webdriver()
    driver.get(BASE_URL)  # iniciamos el web driver con la URL
    wait = WebDriverWait(driver, 10)  # Configuramos tiempo máximo de esperas
    try:
        # comprobamos si hay el pop-up de consentimiento de cookies y lo aceptamos
        cookies = wait.until(EC.presence_of_element_located((By.XPATH, '//div[@id="popup_cookies"]')))
        if cookies:
            cookies.find_element(By.CLASS_NAME, 'boton_cookies').click()
    except Exception as e:
        print(f"No se pudo aceptar el pop-up de cookies. Error: {e}")

    # Los comandos "wait.until(EC.presence_of_element_located(..." esperan hasta que se cargue el elemento
    # a buscar o hasta el tiempo de espera configurado (10 sec). Si no lo configuramos así, el bot (webdriver)
    # irá más rápido que la conexión web, interaccionado con elementos que aún no están disponibles.

    # "EC.presence_of_all_elements_located(..." para buscar más de un elemento (devuelve una lista de elementos)

    try:
        # Obtenemos todos los observatorios
        observatorios_opciones = wait.until(
            EC.presence_of_all_elements_located((By.XPATH, '//select[@id="observatorios"]/option'))
        )
        # iteraremos sobre el rango de observatorios, los contamos
        num_observatorios = len(observatorios_opciones)

        for i in range(num_observatorios):
            # Volvemos a obtener los observatorios, cada vez que enviamos el formulario (botón "Buscar") el DOM se
            # actualiza con nuevos elementos (la página se "destruye" y se vuelve a cargar).
            # Los tenemos que volver a localizar en cada iteración.
            observatorios = wait.until(
                EC.presence_of_all_elements_located((By.XPATH, '//select[@id="observatorios"]/option'))
            )
            observatorio = observatorios[i]
            # guardamos el nombre del observatorio antes de enviar el formulario
            nombre_observatorio = observatorio.text

            # Selector "Meses". El último mes corresponde al valor "anual", el que utilizaremos
            anual = wait.until(
                EC.presence_of_element_located((By.XPATH, '//select[@id="meses"]/option[last()]')))
            anual_txt = anual.text # Seleccionaremos por nombre

            # Selector "Variables". La última variable corresponde al valor "Ver todas"
            todas_variables = wait.until(
                EC.presence_of_element_located((By.XPATH, '//select[@id="variables"]/option[last()]'))
            )
            todas_variables_txt = todas_variables.text # Seleccionaremos por nombre

            # Obtenemos los 3 selectores del formulario. La lista de observatorios, meses y variables
            # Los utilizaremos para seleccionar los valores correspondientes
            select_meses = Select(driver.find_element(By.ID, "meses"))
            select_variables = Select(driver.find_element(By.ID, "variables"))
            select_observatorios = Select(driver.find_element(By.ID, "observatorios"))

            # Seleccionamos los valores correspondientes
            select_meses.select_by_visible_text(anual_txt)
            select_variables.select_by_visible_text(todas_variables_txt)
            select_observatorios.deselect_all() # desmarcamos cualquier opción seleccionada
            select_observatorios.select_by_index(i) # y seleccionamos el observatorio correspondiente


            time.sleep(5) # forzamos 5 segundos de espera en cada petición a la web
            # botón buscar
            buscar_btn = wait.until(EC.presence_of_element_located((By.XPATH, '//input[@value="Buscar"]')))
            buscar_btn.submit() # submit en el formulario (buscar), la página se recargará

            # obtenemos todas las filas de la tabla con los datos del observatorio,
            # filtramos por el <tbody> (sin la 1a fila del encabezado)
            tabla_datos = wait.until(
                EC.presence_of_all_elements_located((By.XPATH, '//table[contains(@class, "tabla_datos")]/tbody/tr'))
            )
            variables = []
            valores = []
            # iteramos sobre cada fila para extraer las dos columnas
            for fila in tabla_datos:
                columnas = fila.find_elements(By.TAG_NAME, "td")
                if len(columnas) != 2: # ignoramos los posibles casos con num. columnas != 2
                    continue
                variables.append(columnas[0].text)
                valores.append(columnas[1].text)

            # Mostramos los datos por consola a modo de control del proceso de extracción
            print(f"Observarorio {nombre_observatorio}:")
            print(variables)
            print(valores)
            print("-" * 50)

            # Guardamos los datos en un objeto Observatorio, dentro del diccionario de observatorios
            dict_observatorios[nombre_observatorio] = Observatorio(nombre_observatorio, variables, valores)


        # Guardamos el diccionario de observatorios en un archivo csv
        create_dataset(dict_observatorios)

    except Exception as e:
        print(e)
    finally:
        driver.quit() # siempre cerrar el webdriver al acabar


if __name__ == "__main__":
    main()

