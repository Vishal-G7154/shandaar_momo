from django.shortcuts import render
from django.db.models import Prefetch
from menu.models import Category, Item, Combo


def home(request):
    context = {
        'bestsellers': Item.objects.filter(is_bestseller=True, is_available=True)[:6],
        'combos': Combo.objects.all(),
    }
    return render(request, 'home.html', context)


def menu(request):
    available = Item.objects.filter(is_available=True)
    categories = Category.objects.prefetch_related(Prefetch('items', queryset=available))
    return render(request, 'menu.html', {'categories': categories, 'combos': Combo.objects.all()})