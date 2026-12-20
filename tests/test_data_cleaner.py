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


def test_validar_tipos_informa_solo_nulos_introducidos(capsys):
    # Arrange
    dataframe = pd.DataFrame({"importe": ["1000", "2000", None, "abc"]})
    esperado = pd.DataFrame({"importe": [1000.0, 2000.0, float("nan"), float("nan")]})
    cleaner = DataCleaner(dataframe)

    # Act
    cleaner.validar_tipos_de_datos(["importe"])
    salida = capsys.readouterr()

    # Assert
    pd.testing.assert_frame_equal(cleaner.df, esperado)
    assert "Nuevos nulos introducidos: 1" in salida.out


def test_validar_tipos_informa_cero_si_no_introduce_nulos(capsys):
    # Arrange
    dataframe = pd.DataFrame({"importe": ["1000", None, "2000"]})
    esperado = pd.DataFrame({"importe": [1000.0, float("nan"), 2000.0]})
    cleaner = DataCleaner(dataframe)

    # Act
    cleaner.validar_tipos_de_datos(["importe"])
    salida = capsys.readouterr()

    # Assert
    pd.testing.assert_frame_equal(cleaner.df, esperado)
    assert "Nuevos nulos introducidos: 0" in salida.out


def test_validar_tipos_acepta_argumento_predeterminado_sin_modificar_dataframe():
    # Arrange
    dataframe = pd.DataFrame({"importe": ["1000", "abc", None]})
    cleaner = DataCleaner(dataframe)
    referencia = cleaner.df.copy(deep=True)

    # Act
    cleaner.validar_tipos_de_datos()

    # Assert
    pd.testing.assert_frame_equal(cleaner.df, referencia)


def test_validar_tipos_acepta_lista_vacia_sin_modificar_dataframe():
    # Arrange
    dataframe = pd.DataFrame({"importe": ["1000", "abc", None]})
    cleaner = DataCleaner(dataframe)
    referencia = cleaner.df.copy(deep=True)

    # Act
    cleaner.validar_tipos_de_datos([])

    # Assert
    pd.testing.assert_frame_equal(cleaner.df, referencia)


@pytest.mark.parametrize("valor_invalido", ["importe", 1, {}, ("importe",)])
def test_validar_tipos_rechaza_argumentos_distintos_de_lista_o_none(valor_invalido):
    # Arrange
    dataframe = pd.DataFrame({"importe": ["1000", "abc"]})
    cleaner = DataCleaner(dataframe)
    referencia = cleaner.df.copy(deep=True)

    # Act / Assert
    with pytest.raises(TypeError, match="debe ser una lista"):
        cleaner.validar_tipos_de_datos(valor_invalido)
    pd.testing.assert_frame_equal(cleaner.df, referencia)


@pytest.mark.parametrize(
    "valor_invalido",
    ["categoria", 1, None, {"categoria": True}],
)
def test_estandarizar_categorias_rechaza_argumentos_que_no_son_listas(
    valor_invalido,
):
    # Arrange
    dataframe = pd.DataFrame({"categoria": [" A ", None]})
    cleaner = DataCleaner(dataframe)
    referencia = cleaner.df.copy(deep=True)

    # Act / Assert
    with pytest.raises(TypeError, match="debe ser una lista"):
        cleaner.estandarizar_categorias(valor_invalido)
    pd.testing.assert_frame_equal(cleaner.df, referencia)


def test_estandarizar_categorias_normaliza_lista_valida_y_preserva_nulos():
    # Arrange
    dataframe = pd.DataFrame({"categoria": [" A ", None, "b "]})
    esperado = pd.DataFrame({"categoria": ["a", None, "b"]})
    cleaner = DataCleaner(dataframe)

    # Act
    cleaner.estandarizar_categorias(["categoria"])

    # Assert
    pd.testing.assert_frame_equal(cleaner.df, esperado)


def test_estandarizar_categorias_acepta_lista_vacia_sin_modificar_dataframe():
    # Arrange
    dataframe = pd.DataFrame({"categoria": [" A ", None]})
    cleaner = DataCleaner(dataframe)
    referencia = cleaner.df.copy(deep=True)

    # Act
    cleaner.estandarizar_categorias([])

    # Assert
    pd.testing.assert_frame_equal(cleaner.df, referencia)


def test_imputar_categoricas_conserva_columna_sin_moda_y_continua():
    # Arrange
    dataframe = pd.DataFrame(
        {
            "solo_nulos": [None, None, None],
            "categoria": ["A", None, "A"],
        }
    )
    esperado = pd.DataFrame(
        {
            "solo_nulos": [None, None, None],
            "categoria": ["A", "A", "A"],
        }
    )
    cleaner = DataCleaner(dataframe)

    # Act
    cleaner.manejar_valores_nulos(imputar_categoricas=True)

    # Assert
    pd.testing.assert_frame_equal(cleaner.df, esperado)


def test_threshold_elimina_solo_columnas_que_superan_proporcion():
    # Arrange
    dataframe = pd.DataFrame(
        {
            "igual_al_umbral": [1, 2, 3, None, None],
            "supera_umbral": [1, 2, None, None, None],
            "completa": [1, 2, 3, 4, 5],
        }
    )
    esperado = pd.DataFrame(
        {
            "igual_al_umbral": [1.0, 2.0, 3.0, float("nan"), float("nan")],
            "completa": [1, 2, 3, 4, 5],
        }
    )
    cleaner = DataCleaner(dataframe)

    # Act
    cleaner.manejar_valores_nulos(
        eliminar_threshold_columnas=True,
        threshold_columnas=0.4,
    )

    # Assert
    pd.testing.assert_frame_equal(cleaner.df, esperado)


def test_threshold_cero_elimina_columnas_con_algun_nulo():
    # Arrange
    dataframe = pd.DataFrame(
        {
            "completa": [1, 2, 3],
            "con_nulo": [1, None, 3],
        }
    )
    esperado = pd.DataFrame({"completa": [1, 2, 3]})
    cleaner = DataCleaner(dataframe)

    # Act
    cleaner.manejar_valores_nulos(
        eliminar_threshold_columnas=True,
        threshold_columnas=0,
    )

    # Assert
    pd.testing.assert_frame_equal(cleaner.df, esperado)


def test_threshold_uno_conserva_todas_las_columnas():
    # Arrange
    dataframe = pd.DataFrame(
        {
            "completa": [1, 2, 3],
            "parcial": [1, None, None],
            "solo_nulos": [None, None, None],
        }
    )
    cleaner = DataCleaner(dataframe)
    esperado = cleaner.df.copy(deep=True)

    # Act
    cleaner.manejar_valores_nulos(
        eliminar_threshold_columnas=True,
        threshold_columnas=1,
    )

    # Assert
    pd.testing.assert_frame_equal(cleaner.df, esperado)


def test_threshold_desactivado_no_elimina_columnas():
    # Arrange
    dataframe = pd.DataFrame(
        {
            "completa": [1, 2, 3],
            "solo_nulos": [None, None, None],
        }
    )
    cleaner = DataCleaner(dataframe)
    esperado = cleaner.df.copy(deep=True)

    # Act
    cleaner.manejar_valores_nulos(
        eliminar_threshold_columnas=False,
        threshold_columnas=0,
    )

    # Assert
    pd.testing.assert_frame_equal(cleaner.df, esperado)


def test_threshold_se_calcula_despues_de_eliminar_filas_clave():
    # Arrange
    dataframe = pd.DataFrame(
        {
            "clave": [1, 1, None, None],
            "valor": [10, None, None, None],
            "completa": ["a", "b", "c", "d"],
        }
    )
    cleaner = DataCleaner(dataframe)

    # Act
    cleaner.manejar_valores_nulos(
        columnas_clave=["clave"],
        eliminar_threshold_columnas=True,
        threshold_columnas=0.5,
    )

    # Assert
    assert cleaner.df.shape == (2, 3)
    assert list(cleaner.df.columns) == ["clave", "valor", "completa"]
    assert cleaner.df["valor"].isnull().sum() == 1


def test_threshold_no_elimina_columnas_si_no_quedan_filas():
    # Arrange
    dataframe = pd.DataFrame(
        {
            "clave": [None, None],
            "solo_nulos": [None, None],
            "parcial": [1, None],
        }
    )
    cleaner = DataCleaner(dataframe)

    # Act
    cleaner.manejar_valores_nulos(
        columnas_clave=["clave"],
        eliminar_threshold_columnas=True,
        threshold_columnas=0.5,
    )

    # Assert
    assert cleaner.df.shape == (0, 3)
    assert list(cleaner.df.columns) == ["clave", "solo_nulos", "parcial"]


def test_manejar_valores_nulos_con_dataframe_inicialmente_vacio_falla():
    # Arrange
    cleaner = DataCleaner(pd.DataFrame({"valor": pd.Series(dtype="float64")}))

    # Act / Assert
    with pytest.raises(ValueError, match="DataFrame está vacío"):
        cleaner.manejar_valores_nulos()
