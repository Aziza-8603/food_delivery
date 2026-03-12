from django.db import models

# Create your models here.

class Restaurant(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    address = models.CharField(max_length=255)
    rating = models.FloatField()
    owner = models.ForeignKey('users.User', on_delete=models.CASCADE, related_name='restaurants')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
    

class MenuItem (models.Model):
    restaurant = models.ForeignKey(Restaurant, on_delete=models.CASCADE, related_name='menu_items')
    name = models.CharField(max_length=100)
    description = models.TextField()
    price = models.FloatField()
    image = models.ImageField(upload_to='menu_images/', null=True, blank=True)
    available = models.BooleanField(default=True)

    def __str__(self):
        return self.name