# caja_registradora.py

# -------------------------------
# Modelos
# -------------------------------

class Producto:
    def __init__(self, codigo, nombre, precio, descuento=0.0):
        self.codigo = codigo
        self.nombre = nombre
        self.precio = precio
        self.descuento = descuento  # porcentaje (ej: 0.10 = 10%)

    def precio_final(self):
        return self.precio * (1 - self.descuento)


class ListaPrecios:
    def __init__(self, productos):
        self.productos = {p.codigo: p for p in productos}

    def obtener_precio_sin_descuento(self, codigo):
        if codigo in self.productos:
            return self.productos[codigo].precio
        raise ValueError("Producto no encontrado")

    def obtener_precio_con_descuento(self, codigo):
        if codigo in self.productos:
            return self.productos[codigo].precio_final()
        raise ValueError("Producto no encontrado")


class Carrito:
    def __init__(self):
        self.productos = []

    def agregar_producto(self, producto):
        self.productos.append(producto)

    def subtotal(self):
        return sum(p.precio for p in self.productos)

    def total_con_descuentos(self):
        return sum(p.precio_final() for p in self.productos)


class CajaRegistradora:
    def __init__(self, lista_precios):
        self.lista_precios = lista_precios
        self.carrito = Carrito()

    def escanear_producto(self, codigo):
        if codigo in self.lista_precios.productos:
            self.carrito.agregar_producto(self.lista_precios.productos[codigo])
        else:
            raise ValueError("Producto no encontrado")

    def calcular_subtotal(self):
        return self.carrito.subtotal()

    def calcular_total(self):
        return self.carrito.total_con_descuentos()

    def finalizar_compra(self, pago_cliente):
        total = self.calcular_total()
        if pago_cliente < total:
            raise ValueError("Pago insuficiente")
        cambio = pago_cliente - total
        return {"subtotal": self.calcular_subtotal(),
                "total": total,
                "pago": pago_cliente,
                "cambio": cambio}


# -------------------------------
# Pruebas unitarias
# -------------------------------

import unittest

class TestCajaRegistradora(unittest.TestCase):
    def setUp(self):
        # Catálogo de prueba
        productos = [
            Producto("001", "Arroz", 50.0),
            Producto("002", "Aceite", 120.0, descuento=0.10),
            Producto("003", "Leche", 80.0)
        ]
        self.lista_precios = ListaPrecios(productos)
        self.caja = CajaRegistradora(self.lista_precios)

    def test_agregar_producto(self):
        self.caja.escanear_producto("001")
        self.assertEqual(len(self.caja.carrito.productos), 1)
        self.assertEqual(self.caja.calcular_subtotal(), 50.0)

    def test_descuento_aplicado(self):
        self.caja.escanear_producto("002")
        total = self.caja.calcular_total()
        self.assertAlmostEqual(total, 108.0)  # 120 - 10%

    def test_finalizar_compra_con_cambio(self):
        self.caja.escanear_producto("001")
        self.caja.escanear_producto("003")
        resultado = self.caja.finalizar_compra(200.0)
        self.assertEqual(resultado["subtotal"], 130.0)
        self.assertEqual(resultado["total"], 130.0)
        self.assertEqual(resultado["cambio"], 70.0)

    def test_pago_insuficiente(self):
        self.caja.escanear_producto("001")
        with self.assertRaises(ValueError):
            self.caja.finalizar_compra(20.0)

    def test_lista_precios_sin_descuento(self):
        precio = self.lista_precios.obtener_precio_sin_descuento("002")
        self.assertEqual(precio, 120.0)

    def test_lista_precios_con_descuento(self):
        precio = self.lista_precios.obtener_precio_con_descuento("002")
        self.assertAlmostEqual(precio, 108.0)

    def test_calcular_subtotal(self):
        self.caja.escanear_producto("001")
        self.caja.escanear_producto("003")
        subtotal = self.caja.calcular_subtotal()
        self.assertEqual(subtotal, 130.0)


if __name__ == "__main__":
    unittest.main()
