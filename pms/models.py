from django.db import models

# Create your models here.
class Product(models.Model):
    product_name = models.CharField(max_length=50)

    class Category(models.TextChoices):
        ELECTRONICS = 'Electronics', 'Electronics'
        CLOTHING = 'Clothing', 'Clothing'
        FOOD = 'Food', 'Food'
        ACCESSORIES = 'Accessories', 'Accessories'

    category = models.CharField(
        max_length=50,
        choices=Category.choices
    )
    price = models.DecimalField(max_digits=10, decimal_places=2)
    quantity = models.IntegerField()

    def __str__(self):
        return self.product_name