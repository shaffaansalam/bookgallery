from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone
# Create your models here.


class BookPost(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='book_posts', default=1)
    title = models.CharField(max_length=200)
    description = models.TextField(max_length=500)
    price = models.DecimalField(max_digits=6, decimal_places=2)
    image = models.ImageField(upload_to='images/', blank=True, null=True)
    upload_time = models.DateTimeField(default=timezone.now)
   
       
class Register(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    address = models.TextField(max_length=255, blank=True)
    phone_number = models.CharField(max_length=15, blank=True)
    about = models.TextField(blank=True, null=True)
    notable_works = models.TextField(blank=True, null=True)


class OrderList(models.Model):
    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Packed', 'Packed'),
        ('Shipped', 'Shipped'),
        ('Delivered', 'Delivered'),
        ('Rejected', 'Rejected'),
    ]

    buyer = models.ForeignKey(User, on_delete=models.CASCADE, related_name='orders')
    book = models.ForeignKey('BookPost', on_delete=models.CASCADE, related_name='orders')
    buyer_address = models.TextField(max_length=255)
    buyer_phone = models.CharField(max_length=15)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES,default='packed')
    order_date = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return f"Order #{self.id} - {self.book.title} by {self.buyer.username}" 