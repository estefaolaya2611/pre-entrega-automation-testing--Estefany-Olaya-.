from utils.helpers import login
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC



def test_login(driver):
    login(driver, "standard_user", "secret_sauce")

#validar inventory.html 

    assert "inventory.html" in driver.current_url

#validar Products y Swag Labs

    title = driver.find_element(By.CLASS_NAME, "app_logo")
    assert title.text == "Swag Labs"
    title = driver.find_element (By.CLASS_NAME, "title")
    assert title.text == "Products"


def test_catalogo_productos ( driver ):
    login(driver, "standard_user", "secret_sauce")

#validar titulo 

    title = driver.find_element (By.CLASS_NAME, "title")
    assert title.text == "Products"

#validar existencia de productos

    productos = driver.find_elements(By.CSS_SELECTOR , "[data-test='inventory-item']")
    assert len(productos) > 0

#validar nombres de productos

    nombre = productos[0].find_element (By.CLASS_NAME, "inventory_item_name")
    assert nombre.text == "Sauce Labs Backpack"

    nombre = productos[1].find_element (By.CLASS_NAME, "inventory_item_name")
    assert nombre.text == "Sauce Labs Bike Light"

    nombre = productos[2].find_element (By.CLASS_NAME, "inventory_item_name")
    assert nombre.text == "Sauce Labs Bolt T-Shirt"

    nombre = productos[3].find_element (By.CLASS_NAME, "inventory_item_name")
    assert nombre.text == "Sauce Labs Fleece Jacket"

    nombre = productos[4].find_element (By.CLASS_NAME, "inventory_item_name")
    assert nombre.text == "Sauce Labs Onesie"

    nombre = productos[5].find_element (By.CLASS_NAME, "inventory_item_name")
    assert nombre.text == "Test.allTheThings() T-Shirt (Red)"

#validar menu de elementos

    menu_btn = driver.find_element(By.ID, "react-burger-menu-btn").click()


def test_agregar_productos_carrito (driver):
    login(driver, "standard_user", "secret_sauce")
    wait = WebDriverWait(driver, 10)

#agregar producto

    nombre_producto = driver.find_element(By.CLASS_NAME, "inventory_item_name").text
    assert nombre_producto == "Sauce Labs Backpack"

    bnt_add = wait.until(
    EC.element_to_be_clickable((By.XPATH,"//button[contains(text(), 'Add to cart')]"))
)
    bnt_add.click()

#validad producto agregado al carrito

    badge = driver.find_element(By.CLASS_NAME, "shopping_cart_badge")
    assert badge.text == "1"

    driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()

    producto_carrito = driver.find_element(By.CLASS_NAME, "inventory_item_name")
    assert producto_carrito.text == nombre_producto 




