import pandas as pd
class DataCleaner:
    def __init__(self, df):
        self.df = df  # Guarda el DataFrame en el atributo 'df' de la instancia

    def informacion_general(self):
        """
        Información general del dataframe
        
        Args:
         df (pd.DataFrame): El DataFrame a analizar
         
        Returns: filtros del dataframe para ver su estructura."""
        
        print("# forma")
        display(self.df.shape)
        
        print("# columnas")
        for i, col in enumerate(self.df.columns):
            print(f"{i} : {col}")
            
        print("\n# Primeras 5 filas")
        display(self.df.head())
        
        print("\n# Últimas 5 filas")
        display(self.df.tail())
        
        print("\n Estadísticas de las columnas numéricas")
        display(self.df.describe())
        
        
        
        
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
            nombres_columnas_a_eliminar (list): Lista de nombres de las columnas a eliminar.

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
    
    def Prueba(self):
        display(self.df) 
        
    def resumen_columnas(self):
     """
     Muestra tipos de datos, cantidad de valores nulos y valores únicos por columna.
     """
     print("# Tipos de datos:")
     display(self.df.dtypes)   #si la columna tiene numeros + cadena = object.  si tiene numeros + NaN (not a number) = float64 pq NaN es un float.  int + float = floats

     print("\n# Valores nulos por columna:")
     display(self.df.isnull().sum())

     print("\n# Valores únicos por columna:")
     display(self.df.nunique())
     
     
    def validar_tipos_de_datos(self, columnas_numericas=None):   #Al establecer columnas_numericas=None, el método puede ser ejecutado sin necesidad de especificar una lista de columnas. 
        #Esto hace que el método sea más flexible y fácil de usar en diferentes situaciones.
        """
        Valida y corrige los tipos de datos de las columnas. Asegura el tipo de datos de columnas numéricas sean numéricas. Introduce valores nulos si hay datos no numéricos.
        Corrige los tipos de datos para asegurar que las columnas numéricas y categóricas estén en el formato correcto.

        Args:
            columnas_numericas (list): Lista de columnas que deberían ser numéricas.
        """
        print("# Validación de tipos de datos")
        print("\nTipos de datos actuales:")
        print(self.df.dtypes)
        # Convertir columnas especificadas a tipo numérico
        if columnas_numericas:
            #None, [], False, '' → son todos valores que en Python se consideran "falsos" al evaluar en un if.  #si le doy un valor a columnas_numericas, entocnes lo toma como True
            for col in columnas_numericas:
                if col in self.df.columns:
                    self.df[col] = pd.to_numeric(self.df[col], errors='coerce')   #coerce convierte los valores no convertibles a números en NaN. to_numeric del módulo pandas (importado como pd), y lo que hace es convertir una serie (columna) de valores a tipo numérico
                    #Sirve cuando tenes palabras en una columna de numeros.
                    # self.df[col○] hace que el df que tiene guardado el objeto se modifique.
                    print(f"\nConvertida '{col}' a tipo numérico. Nuevos nulos introducidos: {self.df[col].isnull().sum()}")
            print("\nTipos de datos después de la conversión:")
            print(self.df.dtypes)
            
    def estandarizar_categorias(self, columnas_categoricas):
        """
        Estandariza el contenido de las columnas categóricas (objects en dtypes) (elimina espacios, convierte a minúsculas, etc.).
        Ej: en género puedo tener Masculino y masculino. Con este método estandarizo todo a minúsculas.

        Args:
            columnas_categoricas (list): Lista de columnas categóricas a estandarizar.
        """
        #voy a poner un código que identifique las colunas de tipo categóricas (object) para luego ingresarlos dentro de columnas_categoricas.
        print("# Estandarización de columnas categóricas")
        for col in columnas_categoricas:
            if col in self.df.columns:   #hace el metodo robusto, verifica que la columna que le pase realmente exista.
                self.df[col] = self.df[col].astype(str).str.strip().str.lower()   # adtype convierte todos los valores a String. str.strip() elimina espacios. str.lower() pasa todo a minuscula.
                print(f"\nEstandarizada columna '{col}':")
                print(self.df[col].value_counts())    #me da la cantidad de valores unicos dentro de la columna luego de la limpieza
        print('\n' + '='*40 + '\n')
        
        
        
        
    def detectar_valores_atipicos(self, columnas_numericas, umbral_iqr=1.5, replace_with="median"):
     """
     Detecta valores atípicos en columnas numéricas usando el método IQR y los reemplaza por la mediana o la media,
     calculada sin incluir los valores atípicos. El método IQR está basado en un método estadístico, que, específicamente
     para un valor de umbral_iqr = 1.5, voy a estar eliminando valores atípicos a aquellos valores que tienen una
     probabilidad de 0.6% de aparecer dada la distribución de los datos. Funciona tanto para distribuciones normales
     como para otras distribuciones. Por lo general se utilizar umbral_iqr 1.5. Si utilizo este umbral para el caso de los salarios,
     aquellos salarios mayores a 6.5 millones serían reemplazados. Esto no está bien porque es un valor válido y no es lo suficientemente
     atipico para eliminarlo. Puedo ajustar el iqr tal que incluya todos los sueldos dentro de los 15 millones por ejemplo (umbral_iqr = 5.75)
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

    
    
    def get_dataframe(self):
         """
        Devuelve el DataFrame actualizado con todas las modificaciones realizadas.
        
        Returns:
            pandas.DataFrame: El DataFrame modificado.
        """
         return self.df
    
    
    
    
    
         
            
    
         
        
     
     


        
            
        
        



# import pandas as pd

# class DataCleaner():
#     def __init__(self,df):
#         self.df = df
        
        
#     def informacion_general(self):
#         print("# forma")
#         display(df.shape)               # (filas, columnas)
#         print("# columnas")
#         for i, col in enumerate(df.columns):        #tambien puedo usar df.columns, pero no es tan util. df.columns crea una lista con las columnas. 
#          print(f"{i} : {col}")                   #enumerate crea una lista donde cada posición de la columna tiene un número asociado que empieza en 0. [(0,Unnamed),(1,donde_estas_trabajando),etc]
#         display(df.columns)             # Lista de nombres de columnas
#         print("# primeras 5 filas")
#         display(df.head())             # Primeras 5 filas
#         print("# últimas 5 filas")
#         display(df.tail())            # Últimas 5 filas
#         print("# información")
#         display(df.info())              # Tipos de datos, nulos, memoria usada
#         print("estadísticas columnas numéricas")
#         display(df.describe())          # Estadísticas de columnas numéricas
        

    
    
    
   
# def informacion_general(self):
#     print("# forma")
#     display(df.shape)               # (filas, columnas)
#     print("# columnas")
#     for i, col in enumerate(df.columns):        #tambien puedo usar df.columns, pero no es tan util. df.columns crea una lista con las columnas. 
#     print(f"{i} : {col}")                   #enumerate crea una lista donde cada posición de la columna tiene un número asociado que empieza en 0. [(0,Unnamed),(1,donde_estas_trabajando),etc]
#     display(df.columns)             # Lista de nombres de columnas
#     print("# primeras 5 filas")
#     display(df.head())             # Primeras 5 filas
#     print("# últimas 5 filas")
#     display(df.tail())            # Últimas 5 filas
#     print("# información")
#     display(df.info())              # Tipos de datos, nulos, memoria usada
#     print("estadísticas columnas numéricas")
#     display(df.describe())          # Estadísticas de columnas numéricas
    
        