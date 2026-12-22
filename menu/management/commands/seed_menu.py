from django.core.management.base import BaseCommand
from menu.models import Category, Item

DATA = {
    'Momos': [
        ('Chicken Steam Momo', 80, False, True), ('Chicken Fry Momo', 90, False, True),
        ('Veg Steam Momo', 60, True, False), ('Veg Fry Momo', 70, True, False),
        ('Paneer Steam Momo', 80, True, False), ('Paneer Fry Momo', 90, True, False),
    ],
    'Snacks': [
        ('Samosa', 25, True, False), ('Daal Kachori', 25, True, False), ('Jalebi', 15, True, False),
    ],
    'Parathas': [
        ('Aaloo Paratha', 40, True, False),
        ('Aaloo Paratha with Curd & Mix Achar', 55, True, False),
        ('Sattu Paratha', 45, True, False),
        ('Sattu Paratha with Curd & Mix Achar', 55, True, False),
    ],
    'Roti': [('Chapati / Roti', 15, True, False)],
}


class Command(BaseCommand):
    help = 'Load the Shandaar MoMo menu'

    def handle(self, *args, **kwargs):
        for i, (cat_name, items) in enumerate(DATA.items()):
            cat, _ = Category.objects.get_or_create(name=cat_name, defaults={'order': i})
            for name, price, veg, best in items:
                Item.objects.get_or_create(
                    category=cat, name=name,
                    defaults={'price': price, 'is_veg': veg, 'is_bestseller': best},
                )
        self.stdout.write(self.style.SUCCESS('Menu loaded'))