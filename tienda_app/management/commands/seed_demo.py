from decimal import Decimal
from django.core.management.base import BaseCommand
from tienda_app.models import Libro, Inventario


class Command(BaseCommand):
    help = 'Crea un libro de demostración sin reiniciar existencias previas.'

    def handle(self, *args, **options):
        libro, _ = Libro.objects.get_or_create(
            titulo='Clean Code en Python', defaults={'precio': Decimal('150.00')}
        )
        Inventario.objects.get_or_create(libro=libro, defaults={'cantidad': 10})
        self.stdout.write(self.style.SUCCESS(f'Libro de prueba: id={libro.pk}, stock={libro.stock_actual}'))
