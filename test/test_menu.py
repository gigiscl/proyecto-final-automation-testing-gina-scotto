from selenium.webdriver.common.by import By
from pages.catalogo_page import CatalogoPage
from pages.menu_page import MenuPage
from utils.logger import logger


def test_menu(driver_logueado):
    logger.info("Iniciando prueba del menó desplegable.")
    catalogo_page = CatalogoPage(driver_logueado)
    menu_page = MenuPage(driver_logueado)

    try:
        assert catalogo_page.existe_menu()
        logger.info("Se verificó que el menú desplegable esta visible")

        menu_page.abrir_menu_desplegable()
        logger.info("Se abrió el menú desplegable.")

        # Se hace click en la opcion About
        menu_page.ir_a_about()
        assert driver_logueado.current_url == "https://saucelabs.com/"
        logger.info("Se accedió correctamente a About")

        menu_page.volver_a_menu()
        assert driver_logueado.current_url == "https://www.saucedemo.com/inventory.html"
        logger.info("Se volvio atras para volver a estar en el menú")

        menu_page.ir_a_catalogo_dinamico()
        assert driver_logueado.current_url == "https://www.saucedemo.com/dynamic-catalog-spinner.html"
        logger.info("Se accedió correctamente al catalogo dinamico")

        menu_page.volver_a_menu()
        logger.info("Se volvio atras para volver a estar en el menú")
        menu_page.abrir_menu_desplegable()
        menu_page.logout()
        assert driver_logueado.current_url == "https://www.saucedemo.com/"
        logger.info("Se cerro sesion correctamente.")
        
    except Exception:
        logger.exception("Hubo un error en la prueba del menú desplegable.")
        raise

