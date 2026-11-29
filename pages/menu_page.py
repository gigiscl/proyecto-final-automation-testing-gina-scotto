from selenium.webdriver.common.by import By

# Modulos necesarios ara agregar esperas con excepciones
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as e


class MenuPage:
    def __init__(self, driver):
        self.driver = driver
        self.espera = WebDriverWait(driver, 10)

    def abrir_menu_desplegable(self):
        self.driver.find_element(By.ID, "react-burger-menu-btn").click()

    def volver_a_menu(self):
        self.driver.back()

    def ir_a_about(self):
        self.espera.until(e.element_to_be_clickable((By.ID,"about_sidebar_link"))).click()

    def ir_a_catalogo_dinamico(self):
        self.espera.until(e.element_to_be_clickable((By.ID,"dynamic_catalog_sidebar_link"))).click()
        self.espera.until(e.element_to_be_clickable((By.CSS_SELECTOR,'[data-test="dynamic-catalog-spinner-link"]'))).click()


    def logout(self):
        self.espera.until(e.element_to_be_clickable((By.ID,"logout_sidebar_link"))).click()



    

        