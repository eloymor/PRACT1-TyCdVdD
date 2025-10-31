import os
import re
import pandas as pd
import numpy as np
from observatorio import Observatorio

def create_dataset(data: dict[str, Observatorio], mapping: dict[str, str]):
    """
    Crea y guarda un dataset en formato csv a partir de un diccionario de Observatorios.
    Utiliza pandas para concatenar los datos de los Observatorios en un único DataFrame.

    :param data: Diccionario con todos los objetos Observatorio.
    :param mapping: Diccionario para mapear nombres de variables a nombres deseados.
    :return: None
    """
    dataset = pd.DataFrame()
    # iteremaos sobre la tabla de cada observatorio y concatenamos en un dataframe
    for observatorio in data.values():
        df = pd.DataFrame(data=observatorio.get_table())
        dataset = pd.concat([dataset, df], axis=0)

    dataset["id_variables"] = dataset["variables"].map(mapping) # columna id_variables
    dataset = dataset.rename(columns={"id": "id_observatorio"})

    # extraemos el valor y la fecha de la columna valores, desempaquetamos en 2 columnas distintas
    dataset["valor"], dataset["fecha"] = zip(*dataset["valores"].apply(extract_value_and_date))

    # reordenamos y quitamos la columna valores (contenía el valor + fecha)
    col_finales = ["id_observatorio", "observatorio", "variables", "id_variables", "valor", "fecha"]
    dataset = dataset[col_finales]

    if not os.path.exists("../dataset"):
        os.makedirs("../dataset")

    dataset.to_csv("../dataset/dataset.csv", index=False)


def extract_value_and_date(row: str) -> tuple[float | str, str | float]:
    """
    Extrae el valor y la fecha de una fila de datos.
    :param row: Fila de datos en formato str.
    :return: Tupla con el valor y fecha extraídos.
    """

    month_map = {
        'ene': 1, 'feb': 2, 'mar': 3, 'abr': 4,
        'may': 5, 'jun': 6, 'jul': 7, 'ago': 8,
        'sept': 9, 'oct': 10, 'nov': 11, 'dic': 12
    }

    # regex para extraer caracteres dentro de ()
    re_exp = r'\(([^)]*)\)'
    value = None
    day = None
    month = None
    year = None

    # Intentamos extraer el dia, mes y año
    matches = re.findall(re_exp, row)

    if 0 < len(matches) < 2: # ejemplo: "(ago. 2003)"
        fecha_str = matches[0].replace("(", "").replace(")", "").strip() # solo trabajamos con la 1a coincidencia
        fechas = fecha_str.split(" ")
        if len(fechas) == 2: # ejemplo: ["ago.", "2003"]
            month = fechas[0].removesuffix(".")
            year = fechas[1]
        if len(fechas) > 2: # ejemplo: ["1", "ago.", "2003"]
            try:
                day = int(fechas[0])
            except ValueError:
                day = fechas[0]
            month = fechas[1].removesuffix(".")
            year = fechas[2]

    # Intentamos concatenar la fecha
    if month:
        month = month_map.get(month.lower(), month)

    if all([day, month, year]):
        fecha = f"{day}/{month}/{year}"
    elif month and year:
        fecha = f"01/{month}/{year}"
    else:
        fecha = np.nan


    # Intentamos extraer el valor. Hay algunos valores tipo str ("ND")
    value_str = row.split("(")[0].strip()
    try:
        value = float(value_str)
    except ValueError:
        value = value_str

    return value, fecha
