from selenium.webdriver.common.by import By
from pages.catalogo_page import CatalogoPage
from pages.filtro_page import FiltroPage
from utils.reader import lector_productos_json
from utils.logger import logger

def test_filtro(driver_logueado):
    filtro_page = FiltroPage(driver_logueado)
    catalogo_page = CatalogoPage(driver_logueado)
    logger.info("Iniciando prueba del filtro.")

    # Se guarda la lista de productos en una variable
    producto = lector_productos_json()[0]
    logger.info("")

    # Se verifica el filtro este visible
    assert catalogo_page.existe_filtro()
    logger.info("Se verificó que el filtro esta visible.")

    # Se cambia el filtro y se verifica el producto que sale primero
    filtro_page.filtro_z_a()
    productos = catalogo_page.lista_productos()

    assert catalogo_page.nombre_primer_producto() != producto["nombre"]

    # Se cambia el filtro a (A to Z) y se verifica que el primer producto sea el correcto
    filtro_page.filtro_a_z()
    assert catalogo_page.nombre_primer_producto() == producto["nombre"]


