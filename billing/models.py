from django.db import models


class Product(models.Model):

    product_id = models.CharField(
        max_length=20,
        unique=True
    )

    name = models.CharField(
        max_length=200
    )

    available_stock = models.PositiveIntegerField()

    price = models.FloatField()

    tax_percentage = models.FloatField()

    def __str__(self):
        return f"{self.product_id} - {self.name}"


class Customer(models.Model):

    email = models.EmailField(
        unique=True
    )

    def __str__(self):
        return self.email


class Purchase(models.Model):

    customer = models.ForeignKey(
        Customer,
        on_delete=models.CASCADE
    )

    purchase_date = models.DateTimeField(
        auto_now_add=True
    )

    subtotal = models.FloatField(default=0)

    tax = models.FloatField(default=0)

    total = models.FloatField(default=0)

    paid_amount = models.FloatField(default=0)

    balance = models.FloatField(default=0)

    def __str__(self):
        return f"Purchase {self.id}"


class PurchaseItem(models.Model):

    purchase = models.ForeignKey(
        Purchase,
        on_delete=models.CASCADE,
        related_name="items"
    )

    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE
    )

    quantity = models.PositiveIntegerField()

    unit_price = models.FloatField()

    tax = models.FloatField()

    total = models.FloatField()

    def __str__(self):
        return self.product.name


class Denomination(models.Model):

    value = models.PositiveIntegerField(
        unique=True
    )

    available_count = models.PositiveIntegerField()

    def __str__(self):
        return str(self.value)