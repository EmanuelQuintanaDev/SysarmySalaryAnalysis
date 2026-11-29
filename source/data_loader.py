import pandas as pd                                         # Importa la librería pandas para manipulación de datos
import os                                                   # Importa el módulo os para interactuar con el sistema operativo
# from sqlalchemy import create_engine                         # Importa la función create_engine de sqlalchemy para bases de datos SQL

class DataLoader:
    """
    Clase para manejar la carga de datos desde archivos CSV y bases de datos SQL.
    """
    def __init__(self, csv_folder):
        """
        Inicializa el DataLoader con la ruta a la carpeta que contiene los archivos CSV.

        Args:
            csv_folder (str): Ruta a la carpeta con los archivos CSV.
        """
        self.csv_folder = csv_folder                        # Guarda la ruta de la carpeta CSV en el atributo del objeto

    def load_csv(self, filename):
        """
        Carga un archivo CSV específico en un DataFrame de pandas.

        Args:
            filename (str): Nombre del archivo CSV a cargar.

        Returns:
            pd.DataFrame: DataFrame con los datos del archivo CSV.
                         Retorna None si el archivo no se encuentra.
        """
        filepath = os.path.join(self.csv_folder, filename) # Construye la ruta completa al archivo CSV
        
        try:                                                # Intenta ejecutar el siguiente bloque de código
            df = pd.read_csv(filepath)                      # Lee el archivo CSV en un DataFrame de pandas
            print(f"Archivo '{filename}' cargado exitosamente.") # Imprime un mensaje de éxito
            return df                                       # Devuelve el DataFrame cargado
        except FileNotFoundError:                           # Si ocurre un error FileNotFoundError
            print(f"Error: El archivo '{filename}' no se encontró en '{self.csv_folder}'.") # Imprime un mensaje de error
            return None                                     # Devuelve None si el archivo no se encontró
        
        