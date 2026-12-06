import pandas as pd
import pytest
from source.data_loader import DataLoader


# TEST 1: comprobar la carga de un archivo válido

def test_load_csv(tmp_path):

    archivo = tmp_path / "prueba.csv"
    archivo.write_text("nombre,edad\nJuan,25\nPedro,30")

    loader = DataLoader(tmp_path)
    resultado = loader.load_csv("prueba.csv")

    esperado = pd.DataFrame({
        "nombre": ["Juan", "Pedro"],
        "edad": [25, 30]
    })

    pd.testing.assert_frame_equal(resultado, esperado)


# TEST 2: comprobar la propagación de la excepción

def test_load_csv_archivo_inexistente(tmp_path):

    loader = DataLoader(tmp_path)

    with pytest.raises(FileNotFoundError):       #se usa pytest para comprobar si lo de abajo genera el error filenotfounderror esperado.
        loader.load_csv("inexistente.csv")