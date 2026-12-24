from django.core.management.base import BaseCommand
from menu.models import Category, Item, Combo

DATA = {
    'Momos': [
        ('Chicken Steam Momo', 80, False, True, 'Juicy minced chicken momos steamed to perfection, served with spicy red chutney.'),
        ('Chicken Fry Momo', 90, False, True, 'Golden-fried chicken momos tossed with chaat masala and signature fiery dip.'),
        ('Chicken Tandoori Momo', 120, False, True, 'Char-grilled chicken momos marinated in smoky tandoori spices and cream.'),
        ('Veg Steam Momo', 60, True, False, 'Fresh cabbage, carrot, and spring onion filling in a delicate steamed wrapper.'),
        ('Veg Fry Momo', 70, True, False, 'Crispy golden-fried vegetable momos served with tangy tomato-garlic chutney.'),
        ('Veg Kurkure Momo', 100, True, True, 'Crunchy cornflakes-crusted veg momos fried crisp and served with mint mayo.'),
        ('Paneer Steam Momo', 80, True, False, 'Soft grated paneer seasoned with herbs and ginger, steamed hot.'),
        ('Paneer Fry Momo', 90, True, False, 'Crispy fried paneer momos with a rich, spiced cottage cheese filling.'),
    ],
    'Snacks': [
        ('Samosa', 25, True, False, 'Flaky, golden pastry stuffed with spiced potatoes and green peas.'),
        ('Daal Kachori', 25, True, False, 'Crisp puffed kachori filled with slow-roasted spiced lentil masala.'),
        ('Jalebi', 15, True, False, 'Hot, crispy coils soaked in saffron-cardamom sugar syrup.'),
        ('Chilli Potato', 95, True, False, 'Crispy potato fingers tossed in spicy Indo-Chinese garlic sauce.'),
    ],
    'Parathas & Roti': [
        ('Aaloo Paratha', 40, True, False, 'Whole-wheat flatbread stuffed with spiced mashed potatoes, cooked with butter.'),
        ('Aaloo Paratha with Curd & Mix Achar', 55, True, False, 'Hot aaloo paratha served with fresh cooling curd and tangy mixed pickle.'),
        ('Sattu Paratha', 45, True, False, 'Traditional roasted gram-flour stuffed paratha with mustard oil and spices.'),
        ('Sattu Paratha with Curd & Mix Achar', 55, True, False, 'Rustic sattu paratha paired with fresh curd and homemade-style achar.'),
        ('Chapati / Roti', 15, True, False, 'Soft, freshly puffed whole-wheat tawa roti.'),
    ],
    'Beverages': [
        ('Masala Chai', 20, True, True, 'Rich, aromatic Indian tea brewed with ginger, cardamom, and fresh milk.'),
        ('Mint Masala Lemonade', 45, True, False, 'Refreshing chilled nimbu pani with crushed mint and roasted cumin.'),
        ('Cold Coffee', 70, True, False, 'Creamy blended iced coffee topped with a light cocoa dust.'),
    ],
}

COMBOS = [
    (
        'Shandaar Steam Combo',
        '6 pcs Veg Steam Momo + 1 Masala Chai + Spicy Red Chutney',
        75,
        True,
    ),
    (
        'Crispy Chicken Feast',
        '6 pcs Chicken Fry Momo + 6 pcs Chicken Steam Momo + 2 Mint Lemonades',
        230,
        False,
    ),
    (
        'Desi Breakfast Combo',
        '2 Aaloo Parathas + Fresh Curd + Mix Achar + 1 Hot Jalebi',
        95,
        True,
    ),
]


class Command(BaseCommand):
    help = 'Load the Shandaar MoMo menu and combos'

    def handle(self, *args, **kwargs):
        for i, (cat_name, items) in enumerate(DATA.items()):
            cat, _ = Category.objects.update_or_create(
                name=cat_name,
                defaults={'order': i},
            )
            for name, price, veg, best, desc in items:
                Item.objects.update_or_create(
                    category=cat,
                    name=name,
                    defaults={
                        'price': price,
                        'is_veg': veg,
                        'is_bestseller': best,
                        'description': desc,
                        'is_available': True,
                    },
                )

        for name, contents, price, veg in COMBOS:
            Combo.objects.update_or_create(
                name=name,
                defaults={
                    'contents': contents,
                    'price': price,
                    'is_veg': veg,
                },
            )

        self.stdout.write(self.style.SUCCESS('Shandaar MoMo menu and combos loaded successfully!'))
