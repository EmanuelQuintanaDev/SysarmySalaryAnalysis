import pandas as pd
class DataCleaner:
    def __init__(self, df: pd.DataFrame):
        if not isinstance(df, pd.DataFrame):
            raise TypeError("El argumento df debe ser un pandas DataFrame")

        self.df = df.copy(deep=True)

    def informacion_general(self):
        """Devuelve información estructural y estadística del DataFrame."""
        columnas_numericas = self.df.select_dtypes(include="number")
        estadisticas = (
            columnas_numericas.describe()
            if not columnas_numericas.columns.empty
            else pd.DataFrame()
        )

        return {
            "forma": self.df.shape,
            "columnas": self.df.columns.tolist(),
            "primeras_filas": self.df.head(),
            "ultimas_filas": self.df.tail(),
            "estadisticas": estadisticas,
        }
        
    def detectar_columnas_duplicadas(self):
        """
        Detecta columnas exactamente iguales en un DataFrame.

        Args:
            df (pd.DataFrame): El DataFrame a analizar.

        Returns:
            dict: Un diccionario donde las claves son strings que indican
                  los pares de columnas duplicadas (ej. "columna_a == columna_b")
                  y los valores son True.
        """
        print("# detector de columnas duplicadas")
        duplicadas_exactas = {}
        columnas = self.df.columns
        for i in range(len(columnas)):
            for j in range(i + 1, len(columnas)):
                col1 = columnas[i]
                col2 = columnas[j]
                if self.df[col1].equals(self.df[col2]):
                    duplicadas_exactas[f"{col1} == {col2}"] = True
        print("Columnas exactamente iguales: ")
        if not len(duplicadas_exactas)==0:
           print(duplicadas_exactas)
        else:
            print("no se encuentran columnas con datos exactamente iguales")
        return duplicadas_exactas
    
    def detectar_filas_duplicadas(self):
        """
        Detecta y muestra las filas duplicadas en un DataFrame.

        Args:
            df (pd.DataFrame): El DataFrame a analizar.

        Returns:
            pd.DataFrame: Un DataFrame que contiene solo las filas duplicadas en caso de encontrar filas duplicadas.
        """
        print("\n# detector de filas duplicadas")
        filas_duplicadas_series = self.df.duplicated()
        filas_duplicadas = self.df[filas_duplicadas_series]
        if filas_duplicadas.empty:        #Este atributo de un DataFrame de pandas devuelve True si el DataFrame no contiene ninguna fila, y False en caso contrario.
            print("no hay filas duplicadas")
        else:
          print("las filas duplicadas son:")
          print(filas_duplicadas)
        return filas_duplicadas
    
    def eliminar_filas_y_columnas(self, indices_filas_a_eliminar, indices_columnas_a_eliminar):
        """
        Elimina columnas de un DataFrame basándose en sus nombres, utilizando el método drop.

        Args:
            df (pd.DataFrame): El DataFrame a modificar.
            indices_filas_a_eliminar(list): Lista con los índices de las columnas a eliminar.
            indices_columnas_a_eliminar(list): Lista con los índices de las filas a eliminar.

        Returns:
            pd.DataFrame: El DataFrame con las columnas especificadas eliminadas.
        """
        if not isinstance(indices_filas_a_eliminar, list):
            raise TypeError("El argumento indices_filas_a_eliminar debe ser una lista")
        
        if not isinstance(indices_columnas_a_eliminar, list):
            raise TypeError("El argumento indices_columnas_a_eliminar debe ser una lista")
        
        df_cleaned_intermedio = self.df.drop(indices_filas_a_eliminar, axis=0, errors='ignore')
        columnas_df_cleaned = df_cleaned_intermedio.columns
        
        columnas_a_eliminar=[]
        for i in indices_columnas_a_eliminar:
         columnas_a_eliminar.append(columnas_df_cleaned[i])
       # nombres_extraidos = [lista_nombres[i] for i in indices_a_extraer]   #list comprehension, usa append automaticamente.
        df_cleaned = df_cleaned_intermedio.drop(columnas_a_eliminar, axis=1, errors='ignore')
       
        
        print(f"Filas eliminadas: {indices_filas_a_eliminar}")
        print(f"Columnas eliminadas: {columnas_a_eliminar}")
        
        self.df = df_cleaned         #IMPORTANTISIMO: agregar esta linea de código actualiza el df del objeto a df_cleaned y se realizan las modificaciones.
        return df_cleaned
        
    def resumen_columnas(self):
        """Devuelve tipos, valores nulos y valores únicos por columna."""
        return pd.DataFrame(
            {
                "tipo": self.df.dtypes.to_numpy(),
                "nulos": self.df.isnull().sum().to_numpy(),
                "unicos": self.df.nunique(dropna=True).to_numpy(),
            },
            index=self.df.columns,
        )
     
    def validar_tipos_de_datos(self, columnas_numericas=None): 
        #Al establecer columnas_numericas=None, el método puede ser ejecutado sin necesidad de especificar una lista de columnas. 
        #Esto hace que el método sea más flexible y fácil de usar en diferentes situaciones.
        """
        Valida y corrige los tipos de datos de las columnas. Asegura el tipo de datos de columnas numéricas sean numéricas. Introduce valores nulos si hay datos no numéricos.
        Corrige los tipos de datos para asegurar que las columnas numéricas y categóricas estén en el formato correcto.

        Args:
            columnas_numericas (list): Lista de columnas que deberían ser numéricas.
        
        Raises:
          TypeError: si el argumento no es del tipo esperado.
        """
        if columnas_numericas is not None and not isinstance(columnas_numericas, list):
            raise TypeError("El argumento columnas_numericas debe ser una lista")
        print("# Validación de tipos de datos")
        print("\nTipos de datos actuales:")
        print(self.df.dtypes)
        # Convertir columnas especificadas a tipo numérico
        if columnas_numericas:
            #None, [], False, '' → son todos valores que en Python se consideran "falsos" al evaluar en un if.  #si le doy un valor a columnas_numericas, entnces lo toma como True
            for col in columnas_numericas:
                if col in self.df.columns:
                    nulos_antes = self.df[col].isnull().sum()
                    self.df[col] = pd.to_numeric(self.df[col], errors='coerce')   #coerce convierte los valores no convertibles a números en NaN.
                   #to_numeric del módulo pandas (importado como pd), y lo que hace es convertir una serie (columna) de valores a tipo numérico
                    #Sirve cuando tenes palabras en una columna de numeros.
                    # self.df[col] hace que el df que tiene guardado el objeto se modifique.
                    nuevos_nulos = self.df[col].isnull().sum() - nulos_antes
                    print(f"\nConvertida '{col}' a tipo numérico. Nuevos nulos introducidos: {nuevos_nulos}")
            print("\nTipos de datos después de la conversión:")
            print(self.df.dtypes)
            
    def estandarizar_categorias(self, columnas_categoricas):
     """
     Estandariza el contenido de las columnas categóricas (objects en dtypes) (elimina espacios, convierte a minúsculas, etc.).
     Ej: en género puedo tener Masculino y masculino. Con este método estandarizo todo a minúsculas.
     Preserva los valores NaN sin convertirlos a 'nan'.

     Args:
        columnas_categoricas (list): Lista de columnas categóricas a estandarizar.
        
     Raises:
      TypeError: si el argumento no es del tipo esperado.
     """
     if not isinstance(columnas_categoricas, list):
         raise TypeError("El argumento columnas_categóricas debe ser una lista")
     print("# Estandarización de columnas categóricas")
     for col in columnas_categoricas:
         if col in self.df.columns:  # Verifica que la columna exista
            # Aplica estandarización solo a valores no nulos, preservando NaN
            mask = self.df[col].notna()  # Máscara para valores no nulos
            self.df.loc[mask, col] = self.df.loc[mask, col].astype(str).str.strip().str.lower()
            print(f"\nEstandarizada columna '{col}':")
            print(self.df[col].value_counts(dropna=False))  # Incluye NaN en el conteo
    
    def detectar_valores_atipicos_limites(self, columnas_numericas_limites, replace_with="median"):
     """
     Detecta valores atípicos en columnas numéricas filtrando aquellos valores que están por encima del valor del límite superior y aquellos que
     están por debajo del valor del límite inferior. Es útil para aquellas distribuciones de datos asimétricas.
     Args:
        columnas_numericas_limites (list): Lista de tuplas con columnas numéricas y sus límites [(columna, limite_inferior, limite_superior), ...]
        replace_with (str): Método para reemplazar los valores atípicos ("median" o "mean"). Por defecto, "median".
     Returns:
        None: Modifica el DataFrame directamente reemplazando los valores atípicos.
     """
     if not isinstance(columnas_numericas_limites, list):
        raise TypeError("El argumento 'columnas_numericas_limites' debe ser una lista.")

     print("# Detección de valores atípicos")
     for col, limite_inferior, limite_superior in columnas_numericas_limites:
        if col not in self.df.columns:
            raise ValueError(f"La columna '{col}' no existe en el DataFrame.")
        if not pd.api.types.is_numeric_dtype(self.df[col]):
            raise ValueError(f"La columna '{col}' debe contener datos numéricos.")

        # Identificar valores atípicos
        outliers = self.df[(self.df[col] < limite_inferior) | (self.df[col] > limite_superior)][col]

        # Imprimir información sobre los valores atípicos
        print(f"\nValores atípicos en '{col}':")
        print(f"Límite inferior: {limite_inferior}, Límite superior: {limite_superior}")
        print(f"Número de valores atípicos: {len(outliers)}")
        if len(outliers) > 0:
            print("Índices de valores atípicos:", outliers.index.tolist())

            # Filtrar los valores no atípicos
            valores_no_atipicos = self.df[(self.df[col] >= limite_inferior) & (self.df[col] <= limite_superior)][col]
            if valores_no_atipicos.empty:
                print(f"No hay valores no atípicos en '{col}'. No se realizarán reemplazos.")
                continue

            # Calcular el valor de reemplazo
            if replace_with == "median":
                valor_reemplazo = valores_no_atipicos.median()
                metodo = "mediana"
            elif replace_with == "mean":
                valor_reemplazo = valores_no_atipicos.mean()
                metodo = "media"
            else:
                raise ValueError("El parámetro 'replace_with' debe ser 'median' o 'mean'.")

            # Reemplazar los valores atípicos
            self.df.loc[(self.df[col] < limite_inferior) | (self.df[col] > limite_superior), col] = valor_reemplazo

            # Imprimir información sobre el reemplazo
            print(f"Se reemplazaron {len(outliers)} valores atípicos en '{col}' por la {metodo} ({valor_reemplazo}) de los valores no atípicos.")    
 
    def detectar_valores_atipicos_iqr(self, columnas_numericas, umbral_iqr=1.5, replace_with="median"):
     """
     Detecta valores atípicos en columnas numéricas usando el método IQR y los reemplaza por la mediana o la media,
     calculada sin incluir los valores atípicos. El método IQR está basado en un método estadístico, que, específicamente
     para un valor de umbral_iqr = 1.5, voy a estar eliminando valores atípicos a aquellos valores que tienen una
     probabilidad de 0.6% de aparecer dada la distribución de los datos. Funciona mejor para distribuciones simétricas.
     
     Args:
         columnas_numericas (list): Lista de columnas numéricas a analizar.
         umbral_iqr (float): Umbral para el rango intercuartílico (IQR).
         replace_with (str): Método para reemplazar los valores atípicos ("median" o "mean"). Por defecto, "median".
                            La mediana es recomendada para distribuciones sesgadas, mientras que la media puede ser más
                            adecuada para distribuciones simétricas.

     Returns:
         None: Modifica el DataFrame directamente reemplazando los valores atípicos.
     """
     
       # Validación de columnas_numericas
     if not isinstance(columnas_numericas, list):
        raise TypeError("El argumento 'columnas_numericas' debe ser una lista.")   #si se ejecuta esto corta el codigo
      # TypeError es una clase de error (exception class) que ya existe en Python.
      
       # Verificar que los elementos sean strings y que las columnas existan y sean numéricas
     for col in columnas_numericas:
        if not isinstance(col, str):
            raise TypeError(f"Todos los elementos de 'columnas_numericas' deben ser strings, pero se encontró: {col} (tipo: {type(col)}).")
        if col not in self.df.columns:
            raise ValueError(f"La columna '{col}' no existe en el DataFrame.")
        if self.df[col].dtype not in ['int64', 'float64']:
            raise ValueError(f"La columna '{col}' no es numérica (tipo: {self.df[col].dtype}). Se esperaba 'int64' o 'float64'.")
        
     # Validación de umbral_iqr
     if not isinstance(umbral_iqr, (int, float)):
        raise TypeError(f"El argumento 'umbral_iqr' debe ser un número (int o float), pero se recibió: {umbral_iqr} (tipo: {type(umbral_iqr)}).")
    
     if umbral_iqr <= 0:
        raise ValueError(f"El argumento 'umbral_iqr' debe ser mayor que 0, pero se recibió: {umbral_iqr}.")
    
     # Validación de replace_with
     if not isinstance(replace_with, str):
        raise TypeError(f"El argumento 'replace_with' debe ser un string, pero se recibió: {replace_with} (tipo: {type(replace_with)}).")
    
     if replace_with not in ["median", "mean"]:
        raise ValueError("El argumento 'replace_with' debe ser 'median' o 'mean'.")
    
     print("# Detección de valores atípicos")
     for col in columnas_numericas:
        if col in self.df.columns and self.df[col].dtype in ['int64', 'float64']:
            # Calcular cuartiles e IQR
            Q1 = self.df[col].quantile(0.25)
            Q3 = self.df[col].quantile(0.75)
            IQR = Q3 - Q1

            # Calcular límites, asegurando que el límite inferior no sea negativo
            limite_inferior = max(0, Q1 - umbral_iqr * IQR)
            limite_superior = Q3 + umbral_iqr * IQR

            # Identificar valores atípicos
            outliers = self.df[(self.df[col] < limite_inferior) | (self.df[col] > limite_superior)][col] #self.df[máscara] selecciona las filas del DataFrame self.df donde la máscara es True. 
            #es decir, devuelve un dataframe donde las filas tienen True para alguna de las dos condiciones. Luego filtro con self.df[máscara][col]. Es decir,
            #del dataframe con filas con outliers, filtro col (una columna en especifico)
            #outliers contiene aquellas filas que tienen datos outliers dentro de la columna col.

            # Imprimir información sobre los valores atípicos
            print(f"\nValores atípicos en '{col}':")
            print(f"Límite inferior: {limite_inferior}, Límite superior: {limite_superior}")
            print(f"Número de valores atípicos: {len(outliers)}")
            if len(outliers) > 0:
                print("Índices de valores atípicos:", outliers.index.tolist())

                # Filtrar los valores no atípicos para calcular la mediana o la media
                valores_no_atipicos = self.df[(self.df[col] >= limite_inferior) & (self.df[col] <= limite_superior)][col]

                # Calcular el valor de reemplazo (mediana o media) sin los outliers
                if replace_with == "median":
                    valor_reemplazo = valores_no_atipicos.median()
                    metodo = "mediana"
                elif replace_with == "mean":
                    valor_reemplazo = valores_no_atipicos.mean()
                    metodo = "media"
                else:
                    raise ValueError("El parámetro 'replace_with' debe ser 'median' o 'mean'.")

                # Reemplazar los valores atípicos
                self.df.loc[(self.df[col] < limite_inferior) | (self.df[col] > limite_superior), col] = valor_reemplazo

                # Imprimir información sobre el reemplazo
                print(f"Se reemplazaron {len(outliers)} valores atípicos en '{col}' por la {metodo} ({valor_reemplazo}) de los valores no atípicos.")

    def manejar_valores_nulos(self, columnas_clave=None, eliminar_threshold_columnas=False, threshold_columnas=0.5, imputar_numericas=False, imputar_categoricas=False):
        """
        Maneja valores nulos eliminando filas o columnas según criterios, o imputándolos.

        Args:
            columnas_clave (list): Lista de columnas donde no se permiten nulos.
            threshold_columnas (float): Umbral para eliminar columnas (porcentaje de nulos).
            imputar_numericas (bool): Si True, imputa valores nulos en columnas numéricas con la mediana.
            imputar_categoricas (bool): Si True, imputa valores nulos en columnas categóricas con la moda.
            
        Raises:
        TypeError: Si los argumentos no son del tipo esperado.
        ValueError: Si los valores de los argumentos están fuera de rango o son inválidos.
        """
        # Validar que el DataFrame no esté vacío
        if self.df.empty:
          raise ValueError("El DataFrame está vacío, no se pueden manejar valores nulos.")
        
        # Validar columnas_clave
        if columnas_clave is not None:
         if not isinstance(columnas_clave, (list,bool)):
            raise TypeError("El argumento 'columnas_clave' debe ser una lista o None.")
        
        # Validar eliminar_threshold_columnas
        if not isinstance(eliminar_threshold_columnas, bool):
          raise TypeError("El argumento 'eliminar_threshold_columnas' debe ser un booleano (True o False).")
      
        # Validar threshold_columnas
        if not isinstance(threshold_columnas, (int, float)):
         raise TypeError("El argumento 'threshold_columnas' debe ser un número (int o float).")
        if not 0 <= threshold_columnas <= 1:
         raise ValueError("El argumento 'threshold_columnas' debe estar entre 0 y 1.")
     
        # Validar imputar_numericas e imputar_categoricas
        if not isinstance(imputar_numericas, bool):
          raise TypeError("El argumento 'imputar_numericas' debe ser un booleano (True o False).")
        if not isinstance(imputar_categoricas, bool):
          raise TypeError("El argumento 'imputar_categoricas' debe ser un booleano (True o False).")
      
        print("# Manejo de valores nulos")
        print("\nValores nulos por columna:")
        print(self.df.isnull().sum())
        # Imputar valores nulos en columnas numéricas
        if imputar_numericas:
            columnas_numericas = self.df.select_dtypes(include=['int64', 'float64']).columns
            for col in columnas_numericas:
                if self.df[col].isnull().sum() > 0:
                    mediana = self.df[col].median()        #ignora los valores nulos por defecto
                    self.df[col] = self.df[col].fillna(mediana)
                    print(f"\nImputados valores nulos en '{col}' con la mediana: {mediana}")
        
        # Imputar valores nulos en columnas categóricas
        if imputar_categoricas:
            columnas_categoricas = self.df.select_dtypes(include=['object']).columns
            for col in columnas_categoricas:
                if self.df[col].isnull().sum() > 0:
                    modas = self.df[col].mode()
                    if modas.empty:
                        continue
                    moda = modas.iloc[0]
                    self.df[col] = self.df[col].fillna(moda)
                    print(f"\nImputados valores nulos en '{col}' con la moda: {moda}")
        
        # Eliminar filas con nulos en columnas clave
        if columnas_clave:
            columnas_clave = [col for col in columnas_clave if col in self.df.columns]
            if not columnas_clave:
                print("\nAdvertencia: Ninguna columna clave está presente en el DataFrame. No se eliminarán filas.")
            else:
                filas_antes = len(self.df)
                self.df = self.df.dropna(subset=columnas_clave)
                print(f"\nFilas eliminadas por nulos en {columnas_clave}: {filas_antes - len(self.df)}")
                print(f"Filas restantes: {len(self.df)}")
        
        # Eliminar columnas con demasiados nulos
        if eliminar_threshold_columnas==True:
         columnas_eliminadas = []
         if len(self.df) > 0:
          proporciones_nulos = self.df.isnull().mean()
          mascara_eliminacion = proporciones_nulos.gt(threshold_columnas).to_numpy()
          columnas_eliminadas = self.df.columns[mascara_eliminacion].tolist()
          self.df = self.df.loc[:, ~mascara_eliminacion]
         print(f"\nColumnas eliminadas por tener más de {threshold_columnas*100}% de nulos: {columnas_eliminadas}")
         print(f"Columnas restantes: {list(self.df.columns)}")
    
    def renombrar_columna(self, nombre_actual, nuevo_nombre):
     """
     Cambia el nombre de una columna en el DataFrame.

     Args:
        nombre_actual (str): Nombre actual de la columna a renombrar.
        nuevo_nombre (str): Nuevo nombre para la columna.

     Raises:
        ValueError: Si la columna actual no existe o si el nuevo nombre ya está en uso.
     """
     if not isinstance(nombre_actual, str) or not isinstance(nuevo_nombre, str):
        raise TypeError("Los argumentos 'nombre_actual' y 'nuevo_nombre' deben ser strings.")

     if nombre_actual not in self.df.columns:
        raise ValueError(f"La columna '{nombre_actual}' no existe en el DataFrame.")

     if nuevo_nombre in self.df.columns:
        raise ValueError(f"El nombre '{nuevo_nombre}' ya está en uso en el DataFrame.")

     self.df.rename(columns={nombre_actual: nuevo_nombre}, inplace=True)
     print(f"Columna '{nombre_actual}' renombrada a '{nuevo_nombre}'.")
    
    def save_to_file(self, file_name):
     """
     Guarda el DataFrame actual en un archivo CSV para su posterior análisis (EDA).
 
     Args:
        file_name (str): Nombre o ruta del archivo CSV donde se guardará el DataFrame.
 
     Raises:
        ValueError: Si el DataFrame está vacío o si el nombre del archivo no es válido.
        TypeError: Si el nombre del archivo no es un string.
     """
     if not isinstance(file_name, str):
         raise TypeError("El argumento 'file_name' debe ser un string.")

     if not file_name.endswith('.csv'):
         file_name = file_name + '.csv'

     if self.df.empty:
         raise ValueError("El DataFrame está vacío, no se puede guardar como CSV.")

     self.df.to_csv(file_name, index=False)
     print(f"El DataFrame fue exitosamente guardado en '{file_name}'.")
     
    def get_dataframe(self):
         """
        Devuelve el DataFrame actualizado con todas las modificaciones realizadas.
        
        Returns:
            pandas.DataFrame: El DataFrame modificado.
        """
         return self.df
       
        
