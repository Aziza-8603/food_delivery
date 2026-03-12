from django.db import models

# Create your models here.

class Delivery(models.Model):
    order = models.OneToOneField('orders.Order', on_delete=models.CASCADE, related_name='delivery')
    courier = models.ForeignKey('users.User', on_delete=models.CASCADE, related_name='deliveries')
    status = models.CharField(max_length=20, choices=[('pending', 'Pending'), ('assigned', 'Assigned'), ('picked_up', 'Picked Up'), ('delivered', 'Delivered')], default='pending')
    location = models.CharField(max_length=255, blank=True, null=True)

    def __str__(self):
        return f"Delivery for Order {self.order.id} by Courier {self.courier.name}"