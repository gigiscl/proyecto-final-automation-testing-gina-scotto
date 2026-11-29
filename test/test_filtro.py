from selenium.webdriver.common.by import By
from pages.catalogo_page import CatalogoPage
from pages.filtro_page import FiltroPage
from utils.logger import logger
from pytest_check import check

def test_filtro(driver_logueado):
    filtro_page = FiltroPage(driver_logueado)
    catalogo_page = CatalogoPage(driver_logueado)
    logger.info("Iniciando prueba del filtro.")

    # Se verifica el filtro este visible
    assert catalogo_page.existe_filtro()
    logger.info("Se verificó que el filtro esta visible.")

    # Se cambia el filtro y se verifica el producto que sale primero
    logger.info("Se usa el filtro de (Z - A)")
    filtro_page.filtro_z_a()
    producto = filtro_page.ordenar_json_z_a()[0]
    check.equal(catalogo_page.nombre_primer_producto(), producto["nombre"], "Falló filtro (Z - a)")
    logger.info("Se verificó que se ordeno correctamente.")

    # Se cambia el filtro a (A to Z) y se verifica que el primer producto sea el correcto
    logger.info("Se cambia el filtro a (A - Z)")
    filtro_page.filtro_a_z()
    producto = filtro_page.ordenar_json_a_z()[0]
    check.equal(catalogo_page.nombre_primer_producto(), producto["nombre"], "Falló filtro (A - Z)")
    logger.info("Se verificó que se ordeno correctamente.")

     # Se cambia el filtro a (mayor a menor) y se verifica que el primer producto sea el correcto
    logger.info("Se cambia el filtro a (mayor a menor precio)")
    filtro_page.filtro_mayor_menor_precio()
    producto = filtro_page.ordenar_json_mayor_menor_precio()[0]
    check.equal(catalogo_page.nombre_primer_producto(), producto["nombre"], "Falló filtro (mayor a menor precio)")
    logger.info("Se verificó que se ordeno correctamente.")

     # Se cambia el filtro a (menor a mayor) y se verifica que el primer producto sea el correcto
    logger.info("Se cambia el filtro a (menor a mayor precio)")
    filtro_page.filtro_menor_mayor_precio()
    producto = filtro_page.ordenar_json_menor_mayor_precio()[0]
    check.equal(catalogo_page.nombre_primer_producto(), producto["nombre"], "Falló filtro (menor a mayor precio)")
    logger.info("Se verificó que se ordeno correctamente.")







