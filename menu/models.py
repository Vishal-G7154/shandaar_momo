from django.db import models


class Category(models.Model):
    name = models.CharField(max_length=50)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order"]
        verbose_name_plural = "categories"

    def __str__(self):
        return self.name


class Item(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name="items")
    name = models.CharField(max_length=100)
    description = models.CharField(max_length=200, blank=True)
    price = models.PositiveIntegerField()
    is_veg = models.BooleanField(default=True)
    image = models.ImageField(upload_to="items/", blank=True)
    is_bestseller = models.BooleanField(default=False)
    is_available = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.name} - ₹{self.price}"


class Combo(models.Model):
    name = models.CharField(max_length=100)
    contents = models.TextField()
    price = models.PositiveIntegerField()
    is_veg = models.BooleanField(default=True)

    def __str__(self):
        return self.name
