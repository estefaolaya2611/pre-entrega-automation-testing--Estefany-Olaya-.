## PRELAB CURSO AUTOMATIZACION
## AUTOR: ESTEFANY OLAYA 


## README:Se utilizó el archivo README.md para comprender la estructura y funcionamiento del proyecto de automatización.

## ESTRUCTURA DEL PROYECTO:
## test: contiene los casos de prueba automatizados realizados con Pytest.
## utils: incluye funciones reutilizables, como la inicialización del driver y el método de login.
## conftest.py: utilizado para la configuración compartida de Pytest y fixtures.
## requirements.txt: contiene las dependencias necesarias para ejecutar el proyecto.
## README.md: documentación general del proyecto

## INSTALACIONES: Para instalar las librerías necesarias del proyecto se utilizó el archivo requirements.txt, el cual contiene las dependencias requeridas para la automatización. La instalación se realizó mediante el siguiente comando: pip install -r requirements.txt

## DATOS Y ELEMENTOS DEL CODIGO: Se categorizaron de manera comprensibles, entre estos variables y funciones.
## test_login
## test_catalogo_productos
## test_agregar_productos_carrito
## login()
## get_driver()

## TEST AUTOMATIZADOS
## Se realizaron 3 Test generales dentro de los cuales se encuentran distintos casos de prueba, identificados de la siguiente manera:
## test_login: Se valida correcto login, se valida inventory.html dentro de la url del mismo, se validan los titulos Products y Swag Labs.
## test_catalogo_productos: Se valida el correcto login, se valida titulo "Products", se valida existencia de productos dentro de la lista, se validan 6 productos dentro de la lista con sus respectivos nombres, se validan elementos adicionales de la interfaz como el menu de opciones. 

## test_agrefar_productos_carrito: Se valida correcto login, se valida el nombre del producto a agregar, se valida por medio de XPATH el funcionamiento del boton "Add to cart", se valida la existencia del numero 1 en el item del carrito de compras, se valida dar clic al carrito de compras, se valida que el producto se haya agregado correctamente.  

## REPORTE: Para la generacion del reporte se utiliza pytest pre-entrega-final/test_saucedemo.py -v --html=reporte.html
