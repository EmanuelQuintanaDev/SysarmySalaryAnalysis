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
