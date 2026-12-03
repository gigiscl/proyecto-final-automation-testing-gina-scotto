from selenium.webdriver.common.by import By
from pages.catalogo_page import CatalogoPage
from pages.carrito_page import CarritoPage
from pages.checkout_page import CheckoutPage
from utils.reader import lector_productos_json
from utils.logger import logger


def test_checkout(driver_logueado):
    logger.info("Iniciando prueba de checkout.")
    catalogo_page = CatalogoPage(driver_logueado)
    carrito_page = CarritoPage(driver_logueado)
    checkout_page = CheckoutPage(driver_logueado)

    try:
        # Asignar a una variable el nombre del primer producto del json
        producto = lector_productos_json()[0]
        logger.info("Capturando primer producto del json.")

        # Se agrega el producto seleccionado al carrito mediante el nombre
        catalogo_page.agregar_producto_carrito(producto["nombre"])
        logger.info("Se agregó el primer producto del json al carrito.")
        
        catalogo_page.ir_al_carrito()
        logger.info("Se redirigio a la pagina del carrito")

        carrito_page.ir_a_checkout()
        logger.info("Se dirigió al chechout.")

        logger.info("Ingresando datos.")
        checkout_page.ingresar_datos("nombre1", "apellido1", 12123231)
        checkout_page.click_continuar()
        logger.info("Se dirigió a la página del pago.")

        # Assert que comprueba el producto que se esta por comprar

        checkout_page.click_finalizar()
        assert driver_logueado.current_url == "https://www.saucedemo.com/checkout-complete.html"
        logger.info("Se finalizo el checkout correctamente.")

        checkout_page.generar_pdf_de_orden()
        logger.info("Se generó un pdf de la orden de compra.")
        
        checkout_page.volver_a_inicio()
        assert driver_logueado.current_url == "https://www.saucedemo.com/inventory.html"
        logger.info("Se volvio al catalogo de la página.")


    except Exception:
        logger.info("Hubo un error en la prueba de checkout.")
        raise

