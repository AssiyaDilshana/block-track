from django.db import models
from django.conf import settings
import hashlib

class Product(models.Model):
    product_name = models.CharField(max_length=200)
    product_id = models.CharField(max_length=100, unique=True)
    description = models.TextField()
    manufacturer = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE
    )
    created_at = models.DateTimeField(auto_now_add=True)
    blockchain_hash = models.CharField(max_length=256, blank=True)

    def save(self, *args, **kwargs):
        if not self.blockchain_hash:
            data = f"{self.product_name}{self.product_id}{self.description}{self.manufacturer}"
            self.blockchain_hash = hashlib.sha256(data.encode()).hexdigest()
        super().save(*args, **kwargs)

    def __str__(self):
        return self.product_name
