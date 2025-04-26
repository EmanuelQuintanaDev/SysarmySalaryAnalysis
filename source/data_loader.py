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
        



# GEMINIS, COMPLETO CON CARGA MUTIPLE DE CSV Y SQL

# import pandas as pd
# import os
# from sqlalchemy import create_engine

# class DataLoader:
#     """
#     Clase para manejar la carga de datos desde archivos CSV y bases de datos SQL.
#     """
#     def __init__(self, csv_folder):
#         """
#         Inicializa el DataLoader con la ruta a la carpeta que contiene los archivos CSV.

#         Args:
#             csv_folder (str): Ruta a la carpeta con los archivos CSV.
#         """
#         self.csv_folder = csv_folder

#     def load_csv(self, filename):
#         """
#         Carga un archivo CSV específico en un DataFrame de pandas.

#         Args:
#             filename (str): Nombre del archivo CSV a cargar.

#         Returns:
#             pd.DataFrame: DataFrame con los datos del archivo CSV.
#                          Retorna None si el archivo no se encuentra.
#         """
#         filepath = os.path.join(self.csv_folder, filename)
#         try:
#             df = pd.read_csv(filepath)
#             print(f"Archivo '{filename}' cargado exitosamente.")
#             return df
#         except FileNotFoundError:
#             print(f"Error: El archivo '{filename}' no se encontró en '{self.csv_folder}'.")
#             return None

#     def load_multiple_csv(self, pattern="*.csv"):
#         """
#         Carga todos los archivos CSV que coinciden con un patrón en la carpeta especificada
#         y los combina en un solo DataFrame.

#         Args:
#             pattern (str, optional): Patrón para filtrar los nombres de los archivos CSV.
#                                      Por defecto es "*.csv" (todos los archivos CSV).

#         Returns:
#             pd.DataFrame: DataFrame combinado con los datos de todos los archivos CSV cargados.
#                          Retorna None si no se encuentra ningún archivo.
#         """
#         all_files = [f for f in os.listdir(self.csv_folder) if f.endswith(".csv")]
#         if not all_files:
#             print(f"Advertencia: No se encontraron archivos CSV en '{self.csv_folder}'.")
#             return None

#         all_df = []
#         for filename in sorted(all_files):  # Ordenamos para asegurar una secuencia lógica (ej: 2018.1 antes de 2018.2)
#             df = self.load_csv(filename)
#             if df is not None:
#                 all_df.append(df)

#         if all_df:
#             combined_df = pd.concat(all_df, ignore_index=True)
#             print("Todos los archivos CSV cargados y combinados exitosamente.")
#             return combined_df
#         else:
#             return None

#     def load_from_sql(self, db_connection_string, table_name, query=None):
#         """
#         Carga datos desde una base de datos SQL en un DataFrame de pandas.

#         Args:
#             db_connection_string (str): Cadena de conexión a la base de datos SQL
#                                          (ejemplo: 'postgresql://user:password@host:port/database').
#             table_name (str): Nombre de la tabla de la cual cargar los datos.
#             query (str, optional): Consulta SQL personalizada para cargar los datos.
#                                    Si se proporciona, se ignorará 'table_name'. Por defecto es None.

#         Returns:
#             pd.DataFrame: DataFrame con los datos de la base de datos SQL.
#                          Retorna None si no se puede conectar o la tabla/consulta falla.
#         """
#         try:
#             engine = create_engine(db_connection_string)
#             if query:
#                 df = pd.read_sql(query, engine)
#                 print(f"Datos cargados exitosamente usando la consulta SQL.")
#             else:
#                 df = pd.read_sql_table(table_name, engine)
#                 print(f"Datos de la tabla '{table_name}' cargados exitosamente.")
#             engine.dispose()  # Cierra la conexión con la base de datos
#             return df
#         except Exception as e:
#             print(f"Error al cargar datos desde SQL: {e}")
#             return None

#     def save_to_sql(self, dataframe, db_connection_string, table_name, if_exists='fail', index=False):
#         """
#         Guarda un DataFrame de pandas en una base de datos SQL.

#         Args:
#             dataframe (pd.DataFrame): DataFrame a guardar.
#             db_connection_string (str): Cadena de conexión a la base de datos SQL.
#             table_name (str): Nombre de la tabla donde se guardarán los datos.
#             if_exists (str, optional): Cómo manejar la tabla si ya existe.
#                                        - 'fail': Levanta un ValueError.
#                                        - 'replace': Borra la tabla y crea una nueva.
#                                        - 'append': Añade los nuevos datos a la tabla existente.
#                                        Por defecto es 'fail'.
#             index (bool, optional): Escribir el índice del DataFrame como una columna. Por defecto es False.
#         """
#         try:
#             engine = create_engine(db_connection_string)
#             dataframe.to_sql(table_name, engine, if_exists=if_exists, index=index)
#             print(f"DataFrame guardado exitosamente en la tabla '{table_name}'.")
#             engine.dispose()
#         except Exception as e:
#             print(f"Error al guardar datos en SQL: {e}")

#     def combine_dataframes(self, list_of_dataframes):
#         """
#         Combina una lista de DataFrames en uno solo.

#         Args:
#             list_of_dataframes (list): Lista de DataFrames de pandas a combinar.

#         Returns:
#             pd.DataFrame: DataFrame combinado.
#                          Retorna None si la lista está vacía.
#         """
#         if not list_of_dataframes:
#             print("Advertencia: La lista de DataFrames está vacía, no se puede combinar nada.")
#             return None
#         combined_df = pd.concat(list_of_dataframes, ignore_index=True)
#         print("DataFrames combinados exitosamente.")
#         return combined_df




















# GROK

# import pandas as pd        #importo la librería entera
# from pathlib import Path   #aca importo una clase desde la librería pathlib

# class DataLoader:
#     def __init__(self, data_dir, file_name):
#         """Inicializa el DataLoader con la ruta del directorio 
#         y el nombre del archivo CSV a cargar
#         Data_dir: corresponde al directorio donde está el archivo CSV
#         file_name: es el nombre del archivo CSV"""
#         self.data_dir = Path(data_dir)   #se aplica la clase Path para evitar problemas de incompatibilidad entre linux, mac y windows. Adecúa los directorios al sistema operativo utilizado.
#         self.file_name = file_name        #recordar que lo que esta a la izquierda es el nombre de la variable que tiene los datos que meto en la clase. Es decir, lo de la izquierda toma los datos de la derecha
#         #que son obtenidos de los datos que ingreso a la clase.
        
#     def load_csv(self):
#         """Carga el archivo CSV especificado desde el directorio
#         Returns: pd.DataFrame"""
#         #Construye la ruta completa del archivo
#         file_path = self.data_dir/self.file_name
        
#         if not file_path.exists():  #file_path booleano que devuelve True o False. if condición=True se ejecuta el código. Me interesa ejecutar el código si no existe. if not False = if True y ejecuto código
#             raise FileNotFoundError(f"No se encontró el archivo {file_path} en el directorio especificado.")    # raise detiene el programa y notifica el problema. Me saldría un cartel que diría: FileNotFoundError: No se encontro blabla.
        
#         #Carga del CSV
#         #1. ¿Qué hacen try y except?
#         # try y except son estructuras de manejo de excepciones en Python que se usan para controlar errores que podrían ocurrir durante la ejecución del código.
#         # try: Dentro del bloque try, colocas el código que podría fallar (es decir, que podría lanzar una excepción). En este caso, estamos intentando:
#         # Leer el archivo CSV con pd.read_csv(file_path).
#         # Agregar una columna "year" al DataFrame.
#         # Imprimir un mensaje con las dimensiones del DataFrame.
#         # Devolver el DataFrame.
#         # except: Si ocurre una excepción dentro del bloque try, el programa no se detiene abruptamente. En lugar de eso, se ejecuta el bloque except, donde puedes manejar el error de forma controlada.
#         try:
#             df = pd.read_csv(file_path)
#             df["year"] = "2025.1"  # Agrega la columna 'year' con el valor fijo
#             print(f"Cargado {file_path.name} con {len(df)} filas y {len(df.columns)} columnas.")
#             return df
#         except Exception as e:         #Exception: Es la clase base para casi todas las excepciones en Python. Al usar except Exception, estamos capturando cualquier tipo de excepción que ocurra en el bloque try (por ejemplo, ValueError, TypeError, UnicodeDecodeError, etc.).
#             print(f"Error al cargar {file_path.name}: {e}")        
#             raise        #raise: Vuelve a lanzar la misma excepción que se capturó, para que el programa se detenga y el error sea visible.

# # if __name__ == "__main__":
# #     # Ejemplo de uso
# #     loader = DataLoader("data/raw/", "survey_2025_1.csv")
# #     df = loader.load_csv()
# #     print(df.head())