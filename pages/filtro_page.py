from selenium.webdriver.common.by import By

# Modulos necesarios ara agregar esperas con excepciones
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as e

from utils.reader import lector_productos_json

class FiltroPage:
    def __init__(self, driver):
        self.driver = driver
        self.espera = WebDriverWait(driver, 10)

    def seleccionar_opcion(self, opcion):
        # Hace click en el filtro para que despliegue sus ociones
        self.espera.until(e.element_to_be_clickable((By.CLASS_NAME,"product_sort_container"))).click()
        # Hace click en la opcion pasada por parametro
        self.espera.until(e.element_to_be_clickable((By.CSS_SELECTOR, f"option[value='{opcion}']"))).click()

    def filtro_a_z(self):
        self.seleccionar_opcion("az")

    def filtro_z_a(self):
        self.seleccionar_opcion("za")

    def filtro_menor_mayor_precio(self):
        self.seleccionar_opcion("lohi")


    def filtro_mayor_menor_precio(self):
            self.seleccionar_opcion("hilo")

    def obtener_nombre(self, producto):
        return producto["nombre"]

    def obtener_precio(self, producto):
            return producto["precio"]

    def ordenar_json_z_a(self):
        productos = lector_productos_json()
        productos_ordenados_z_a = sorted(productos, key=self.obtener_nombre, reverse=True)
        return productos_ordenados_z_a

    def ordenar_json_a_z(self):
        # Para un json ya ordenado
        return lector_productos_json()

    def ordenar_json_menor_mayor_precio(self):
        productos = lector_productos_json()
        productos_ordenados_menor_mayor_precio = sorted(productos, key=self.obtener_precio)
        return productos_ordenados_menor_mayor_precio

    def ordenar_json_mayor_menor_precio(self):
        productos = lector_productos_json()
        productos_ordenados_mayor_menor_precio = sorted(productos, key=self.obtener_precio, reverse=True)
        return productos_ordenados_mayor_menor_precio

    

         
