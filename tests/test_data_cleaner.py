import pandas as pd
import pytest

from source.data_cleaner import DataCleaner


def test_constructor_conserva_contenido_de_dataframe_valido():
    # Arrange
    dataframe = pd.DataFrame(
        {
            "nombre": ["Ana", "Bruno"],
            "edad": [28, 35],
        }
    )

    # Act
    cleaner = DataCleaner(dataframe)

    # Assert
    pd.testing.assert_frame_equal(cleaner.df, dataframe)


def test_constructor_acepta_dataframe_vacio():
    # Arrange
    dataframe_vacio = pd.DataFrame()

    # Act
    cleaner = DataCleaner(dataframe_vacio)

    # Assert
    assert cleaner.df.empty
    pd.testing.assert_frame_equal(cleaner.df, dataframe_vacio)


def test_constructor_rechaza_tipo_incorrecto():
    # Arrange
    valor_invalido = "no es un DataFrame"

    # Act / Assert
    with pytest.raises(TypeError):
        DataCleaner(valor_invalido)


def test_modificar_dataframe_del_cleaner_no_modifica_el_original():
    # Arrange
    dataframe_original = pd.DataFrame(
        {
            "nombre": ["Ana", "Bruno"],
            "edad": [28, 35],
        }
    )
    referencia_original = dataframe_original.copy(deep=True)
    cleaner = DataCleaner(dataframe_original)

    # Act
    cleaner.df.loc[0, "edad"] = 29

    # Assert
    assert cleaner.df.loc[0, "edad"] == 29
    pd.testing.assert_frame_equal(dataframe_original, referencia_original)


def test_informacion_general_devuelve_resumen_de_dataframe_mixto():
    # Arrange
    dataframe = pd.DataFrame(
        {
            "nombre": ["Ana", "Bruno", "Carlos", "Diana", "Elena", "Fernando"],
            "edad": [20, 30, 40, 50, 60, 70],
        }
    )
    primeras_filas_esperadas = pd.DataFrame(
        {
            "nombre": ["Ana", "Bruno", "Carlos", "Diana", "Elena"],
            "edad": [20, 30, 40, 50, 60],
        },
        index=[0, 1, 2, 3, 4],
    )
    ultimas_filas_esperadas = pd.DataFrame(
        {
            "nombre": ["Bruno", "Carlos", "Diana", "Elena", "Fernando"],
            "edad": [30, 40, 50, 60, 70],
        },
        index=[1, 2, 3, 4, 5],
    )
    cleaner = DataCleaner(dataframe)

    # Act
    resultado = cleaner.informacion_general()

    # Assert
    assert set(resultado) == {
        "forma",
        "columnas",
        "primeras_filas",
        "ultimas_filas",
        "estadisticas",
    }
    assert resultado["forma"] == (6, 2)
    assert resultado["columnas"] == ["nombre", "edad"]
    pd.testing.assert_frame_equal(
        resultado["primeras_filas"], primeras_filas_esperadas
    )
    pd.testing.assert_frame_equal(resultado["ultimas_filas"], ultimas_filas_esperadas)
    assert not resultado["primeras_filas"].equals(resultado["ultimas_filas"])
    assert list(resultado["estadisticas"].columns) == ["edad"]
    assert resultado["estadisticas"].loc["count", "edad"] == 6
    assert resultado["estadisticas"].loc["mean", "edad"] == 45


def test_informacion_general_acepta_dataframe_vacio_sin_columnas():
    # Arrange
    dataframe = pd.DataFrame()
    cleaner = DataCleaner(dataframe)

    # Act
    resultado = cleaner.informacion_general()

    # Assert
    assert resultado["forma"] == (0, 0)
    assert resultado["columnas"] == []
    pd.testing.assert_frame_equal(resultado["primeras_filas"], pd.DataFrame())
    pd.testing.assert_frame_equal(resultado["ultimas_filas"], pd.DataFrame())
    pd.testing.assert_frame_equal(resultado["estadisticas"], pd.DataFrame())


def test_informacion_general_acepta_esquema_numerico_sin_registros():
    # Arrange
    dataframe = pd.DataFrame({"edad": pd.Series(dtype="int64")})
    muestra_esperada = pd.DataFrame({"edad": pd.Series(dtype="int64")})
    estadisticas_esperadas = pd.DataFrame(
        {
            "edad": [
                0.0,
                float("nan"),
                float("nan"),
                float("nan"),
                float("nan"),
                float("nan"),
                float("nan"),
                float("nan"),
            ]
        },
        index=["count", "mean", "std", "min", "25%", "50%", "75%", "max"],
    )
    cleaner = DataCleaner(dataframe)

    # Act
    resultado = cleaner.informacion_general()

    # Assert
    assert resultado["forma"] == (0, 1)
    assert resultado["columnas"] == ["edad"]
    pd.testing.assert_frame_equal(resultado["primeras_filas"], muestra_esperada)
    pd.testing.assert_frame_equal(resultado["ultimas_filas"], muestra_esperada)
    pd.testing.assert_frame_equal(resultado["estadisticas"], estadisticas_esperadas)
    assert resultado["estadisticas"].loc["count", "edad"] == 0


def test_informacion_general_devuelve_estadisticas_vacias_para_solo_texto():
    # Arrange
    dataframe = pd.DataFrame(
        {
            "nombre": ["Ana", "Bruno", "Carlos"],
            "ciudad": ["Córdoba", "Rosario", "Mendoza"],
        },
        index=[10, 20, 30],
    )
    muestra_esperada = pd.DataFrame(
        {
            "nombre": ["Ana", "Bruno", "Carlos"],
            "ciudad": ["Córdoba", "Rosario", "Mendoza"],
        },
        index=[10, 20, 30],
    )
    cleaner = DataCleaner(dataframe)

    # Act
    resultado = cleaner.informacion_general()

    # Assert
    assert resultado["forma"] == (3, 2)
    assert resultado["columnas"] == ["nombre", "ciudad"]
    pd.testing.assert_frame_equal(resultado["primeras_filas"], muestra_esperada)
    pd.testing.assert_frame_equal(resultado["ultimas_filas"], muestra_esperada)
    pd.testing.assert_frame_equal(resultado["estadisticas"], pd.DataFrame())


def test_informacion_general_no_modifica_dataframe_del_cleaner():
    # Arrange
    dataframe = pd.DataFrame(
        {
            "nombre": ["Ana", "Bruno"],
            "edad": pd.Series([20, 30], index=[4, 8], dtype="int64"),
        },
        index=[4, 8],
    )
    cleaner = DataCleaner(dataframe)
    referencia = cleaner.df.copy(deep=True)

    # Act
    cleaner.informacion_general()

    # Assert
    pd.testing.assert_frame_equal(cleaner.df, referencia)


def test_informacion_general_no_genera_salida_por_pantalla(capsys):
    # Arrange
    dataframe = pd.DataFrame({"edad": [20, 30]})
    cleaner = DataCleaner(dataframe)

    # Act
    cleaner.informacion_general()
    salida = capsys.readouterr()

    # Assert
    assert salida.out == ""
    assert salida.err == ""


def test_resumen_columnas_devuelve_tipos_nulos_y_unicos_de_datos_mixtos():
    # Arrange
    dataframe = pd.DataFrame(
        {
            "nombre": pd.Series(["Ana", "Ana", None], dtype="string"),
            "edad": pd.Series([20, 30, 30], dtype="Int64"),
            "puntaje": pd.Series([1.5, None, 1.5], dtype="float64"),
            "solo_nulos": pd.Series([None, None, None], dtype="object"),
        }
    )
    esperado = pd.DataFrame(
        {
            "tipo": [
                pd.StringDtype(),
                pd.Int64Dtype(),
                pd.api.types.pandas_dtype("float64"),
                pd.api.types.pandas_dtype("object"),
            ],
            "nulos": [1, 0, 1, 3],
            "unicos": [1, 2, 1, 0],
        },
        index=["nombre", "edad", "puntaje", "solo_nulos"],
    )
    cleaner = DataCleaner(dataframe)

    # Act
    resultado = cleaner.resumen_columnas()

    # Assert
    assert isinstance(resultado, pd.DataFrame)
    pd.testing.assert_frame_equal(resultado, esperado, check_dtype=False)
    assert all(not isinstance(tipo, str) for tipo in resultado["tipo"])


def test_resumen_columnas_acepta_dataframe_sin_columnas():
    # Arrange
    cleaner = DataCleaner(pd.DataFrame())

    # Act
    resultado = cleaner.resumen_columnas()

    # Assert
    assert isinstance(resultado, pd.DataFrame)
    assert list(resultado.columns) == ["tipo", "nulos", "unicos"]
    assert resultado.index.empty
    assert resultado.empty


def test_resumen_columnas_acepta_esquema_sin_registros():
    # Arrange
    dataframe = pd.DataFrame(
        {
            "cantidad": pd.Series(dtype="int64"),
            "categoria": pd.Series(dtype="string"),
            "fecha": pd.Series(dtype="datetime64[ns]"),
        }
    )
    esperado = pd.DataFrame(
        {
            "tipo": [
                pd.api.types.pandas_dtype("int64"),
                pd.StringDtype(),
                pd.api.types.pandas_dtype("datetime64[ns]"),
            ],
            "nulos": [0, 0, 0],
            "unicos": [0, 0, 0],
        },
        index=["cantidad", "categoria", "fecha"],
    )
    cleaner = DataCleaner(dataframe)

    # Act
    resultado = cleaner.resumen_columnas()

    # Assert
    pd.testing.assert_frame_equal(resultado, esperado, check_dtype=False)
    assert all(not isinstance(tipo, str) for tipo in resultado["tipo"])


def test_resumen_columnas_no_modifica_dataframe_del_cleaner():
    # Arrange
    dataframe = pd.DataFrame(
        {
            "categoria": pd.Series(["A", None], dtype="string"),
            "valor": pd.Series([10, None], dtype="Int64"),
        }
    )
    dataframe.index = ["fila_1", "fila_2"]
    cleaner = DataCleaner(dataframe)
    referencia = cleaner.df.copy(deep=True)

    # Act
    cleaner.resumen_columnas()

    # Assert
    pd.testing.assert_frame_equal(cleaner.df, referencia)


def test_resumen_columnas_no_genera_salida_por_pantalla(capsys):
    # Arrange
    cleaner = DataCleaner(pd.DataFrame({"edad": [20, 30]}))

    # Act
    cleaner.resumen_columnas()
    salida = capsys.readouterr()

    # Assert
    assert salida.out == ""
    assert salida.err == ""
