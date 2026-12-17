from django.db import models

# Create your models here.
class Ingredient(models.Model):
    ingredient_name = models.CharField(max_length=255, null=True, blank=True)

    def __str__(self):
            return f"{self.ingredient_name}"
        
class Product(models.Model):
    product_slug = models.SlugField(unique=True, null=True, blank=True)
    product_name = models.CharField(max_length=255, null=True, blank=True)
    product_desc = models.TextField(null=True, blank=True)
    product_price = models.DecimalField(max_digits=7, decimal_places=2, null=True, blank=True)
    product_image = models.ImageField(upload_to="product/")
    product_title = models.CharField(max_length=255, null=True, blank=True)
    # Many-to-many
    product_ingredients = models.ManyToManyField(Ingredient, null=True, blank=True)
    def __str__(self):
        return f"{self.product_name}"
    
class Sale(models.Model):
    # One-to-One
    sale_product = models.OneToOneField(Product, on_delete=models.CASCADE, null=True, blank=True)
    sale_percentage = models.IntegerField(null=True, blank=True)
    
    def __str__(self):
        return f"{self.sale_percentage}% {self.sale_product.product_name}"
    
    @property
    def salePrice(self):
        if self.sale_percentage and self.sale_product.product_price:
            ulja = (self.sale_product.product_price*self.sale_percentage)/100
            newprice = self.sale_product.product_price - ulja
            return newprice
        else:
            return None
    