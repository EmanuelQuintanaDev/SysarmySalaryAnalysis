import os
from pathlib import Path

import pandas as pd


class DataLoader:
    """Carga datos desde archivos CSV."""

    def __init__(self, csv_folder: str | Path):
        self.csv_folder = csv_folder

    def load_csv(self, filename: str) -> pd.DataFrame:
        """
        Carga un archivo CSV.

        Raises:
            FileNotFoundError: Si el archivo no existe.
        """
        filepath = os.path.join(self.csv_folder, filename)

        try:
            df = pd.read_csv(filepath)
            print(f"Archivo '{filename}' cargado exitosamente.")
            return df

        except FileNotFoundError:
            print(f"Error: El archivo '{filename}' no se encontró en '{self.csv_folder}'.")
            raise
        