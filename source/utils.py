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
    for observatorio in data.values():
        df = pd.DataFrame(data=observatorio.get_table())
        dataset = pd.concat([dataset, df], axis=0)

    dataset["id_variables"] = dataset["variables"].map(mapping)

    dataset["valor"], dataset["fecha"] = zip(*dataset["valores"].apply(extract_value_and_date))

    if not os.path.exists("../dataset"):
        os.makedirs("../dataset")

    dataset.to_csv("../dataset/dataset.csv", index=False)


def extract_value_and_date(row: str) -> tuple[float | str, str | float]:
    """
    Extrae el valor y la fecha de una fila de datos.
    :param row: Fila de datos en formato str.
    :return: Tupla con el valor, día, mes y año extraídos.
    """

    month_map = {
        'ene': 1, 'feb': 2, 'mar': 3, 'abr': 4,
        'may': 5, 'jun': 6, 'jul': 7, 'ago': 8,
        'sep': 9, 'oct': 10, 'nov': 11, 'dic': 12
    }

    re_exp = r'\(([^)]*)\)'
    value = None
    day = None
    month = None
    year = None

    # Intentamos extraer el dia, mes y año
    matches = re.findall(re_exp, row)
    if 0 < len(matches) < 2:
        fecha_str = matches[0].replace("(", "").replace(")", "").strip()
        fechas = fecha_str.split(" ")
        if len(fechas) == 2:
            month = fechas[0].removesuffix(".")
            year = fechas[1]
        if len(fechas) > 2:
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
