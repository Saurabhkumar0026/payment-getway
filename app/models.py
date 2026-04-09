from django.db import models

# Create your models here.
class Order(models.Model):
    order_id=models.CharField(max_length=100)
    amount=models.IntegerField()
    razorpay_id=models.CharField(max_length=100,blank=True)
    status=models.BooleanField(default=False)
