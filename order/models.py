from django.db import models
from django.contrib.auth.models import User

from product.models import Product

class Order(models.Model):
    class Status(models.TextChoices):
        PANDING = "Pand","Panding"
        PAID = "Paid","Paid"
        CANCELLED = "CANC","Cancelled"

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    create_at = models.DateTimeField(auto_now_add=True)
    total_price = models.PositiveBigIntegerField()
    status = models.CharField(max_length=4,choices=Status.choices,default=Status.PANDING)


class OrderItem(models.Model):
    order = models.ForeignKey(Order,on_delete=models.CASCADE)
    product = models.ForeignKey(Product,on_delete=models.CASCADE)
    quantity = models.PositiveSmallIntegerField()
    price = models.PositiveBigIntegerField

