import pandas as pd
from zenml import step
import logging


class IngestData:
    """
    Classe responsable de l’ingestion de données à partir d’un chemin donné.
    """

    def __init__(self, path_data: str):
        """
        Initialise la classe avec le chemin ou les données.

        :param path_data: Chemin vers les données ou objet de données.
        """
        self.path_data = path_data

    def get_data(self) -> pd.DataFrame:
        """
        Charge les données en DataFrame pandas.

        :return: DataFrame contenant les données ingérées.
        """
        logging.info(f"Ingest data from {self.path_data}")
        return pd.DataFrame(self.path_data)


@step
def ingest_data(path: str) -> pd.DataFrame:
    """
    Étape ZenML : ingérer des données depuis un chemin.

    :param path: Chemin des données à ingérer.
    :return: DataFrame pandas contenant les données.
    """
    try:
        ingest = IngestData(path)
        df = ingest.get_data()
        return df
    except Exception as e:
        logging.error(f"Erreur pendant ingesting data : {e}")
        raise e