import os
import pandas as pd
from observatorio import Observatorio

def create_dataset(data: dict[str, Observatorio]):
    """
    Crea y guarda un dataset en formato csv a partir de un diccionario de Observatorios.
    Utiliza pandas para concatenar los datos de los Observatorios en un único DataFrame.

    :param data: Diccionario con todos los objetos Observatorio.
    :return: None
    """
    dataset = pd.DataFrame()
    for observatorio in data.values():
        df = pd.DataFrame(data=observatorio.get_table())
        dataset = pd.concat([dataset, df], axis=0)

    if not os.path.exists("../dataset"):
        os.makedirs("../dataset")

    dataset.to_csv("../dataset/dataset.csv", index=False)
