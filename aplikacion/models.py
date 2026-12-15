from django.db import models

# Create your models here.
class Product(models.Model):
    product_slug = models.SlugField(unique=True, null=True, blank=True)
    product_name = models.CharField(max_length=255, null=True, blank=True)
    product_desc = models.TextField(null=True, blank=True)
    product_price = models.DecimalField(max_digits=7, decimal_places=2, null=True, blank=True)
    product_image = models.ImageField(upload_to="product/")
    
    def __str__(self):
        return f"{self.product_name}"