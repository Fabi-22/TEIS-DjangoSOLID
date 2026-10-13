from decimal import Decimal
from unittest.mock import patch
from django.test import TestCase
from rest_framework.test import APIClient
from tienda_app.models import Libro, Inventario, Orden


class CompraDeploymentTests(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.libro = Libro.objects.create(titulo='Libro de prueba', precio=Decimal('150.00'))
        self.stock = Inventario.objects.create(libro=self.libro, cantidad=2)

    def test_get_returns_json_without_creating_order(self):
        for path in ['/api/v1/comprar/', '/tienda/api/v1/comprar/']:
            response = self.client.get(path)
            self.assertEqual(response.status_code, 200)
            self.assertEqual(response.json()['estado'], 'disponible')
        self.assertEqual(Orden.objects.count(), 0)

    @patch.dict('os.environ', {'PAYMENT_PROVIDER': 'MOCK'})
    def test_purchase_persists_and_decreases_stock(self):
        response = self.client.post('/api/v1/comprar/', {
            'libro_id': self.libro.pk, 'direccion_envio': 'Direccion ficticia'
        }, format='json')
        self.assertEqual(response.status_code, 201)
        self.stock.refresh_from_db()
        self.assertEqual(self.stock.cantidad, 1)
        self.assertEqual(Orden.objects.get().total, Decimal('178.50'))

    def test_invalid_payload_does_not_create_order(self):
        response = self.client.post('/api/v1/comprar/', {}, format='json')
        self.assertEqual(response.status_code, 400)
        self.assertEqual(Orden.objects.count(), 0)

    @patch.dict('os.environ', {'PAYMENT_PROVIDER': 'MOCK'})
    def test_no_stock_returns_conflict_without_order(self):
        self.stock.cantidad = 0
        self.stock.save()
        response = self.client.post('/api/v1/comprar/', {
            'libro_id': self.libro.pk, 'direccion_envio': 'Direccion ficticia'
        }, format='json')
        self.assertEqual(response.status_code, 409)
        self.assertEqual(Orden.objects.count(), 0)
