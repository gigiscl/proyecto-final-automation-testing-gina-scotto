from selenium.webdriver.common.by import By

# Modulos necesarios para agregar esperas con excepciones
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as e


class CheckoutPage:
    def __init__(self, driver):
        self.driver = driver
        self.espera = WebDriverWait(driver, 10)

    def ingresar_nombre(self, nombre):
        self.driver.find_element(By.ID, "first-name").send_keys(nombre)

    def ingresar_apellido(self, apellido):
        self.driver.find_element(By.ID, "last-name").send_keys(apellido)

    def ingresar_codigo_postal(self, postal):
        self.driver.find_element(By.ID, "postal-code").send_keys(postal)

    def ingresar_datos(self, nombre, apellido, postal):
        self.ingresar_nombre(nombre)
        self.ingresar_apellido(apellido)
        self.ingresar_codigo_postal(postal)

    def click_continuar(self):
        self.espera.until(e.element_to_be_clickable((By.ID,"continue"))).click()

    def click_finalizar(self):
        self.espera.until(e.element_to_be_clickable((By.ID,"finish"))).click()

    def generar_pdf_de_orden(self):
        self.espera.until(e.element_to_be_clickable((By.ID,"generate-pdf-order"))).click()

    def volver_a_inicio(self):
        self.espera.until(e.element_to_be_clickable((By.ID,"back-to-products"))).click()

        


    