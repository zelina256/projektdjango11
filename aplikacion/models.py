from django.db import models

# Create your models here.
class Ingredient(models.Model):
    ingredient_name = models.CharField(max_length=255, null=True, blank=True)

    def __str__(self):
            return f"{self.ingredient_name}"

class Category(models.Model):
    category_name = models.CharField(max_length=255, null=True, blank=True)

    def __str__(self):
            return f"{self.category_name}"   
     
class Product(models.Model):
    product_slug = models.SlugField(unique=True, null=True, blank=True)
    product_name = models.CharField(max_length=255, null=True, blank=True)
    product_desc = models.TextField(null=True, blank=True)
    product_price = models.DecimalField(max_digits=7, decimal_places=2, null=True, blank=True)
    product_image = models.ImageField(upload_to="product/")
    product_title = models.CharField(max_length=255, null=True, blank=True)
    # Many-to-many
    product_ingredients = models.ManyToManyField(Ingredient, blank=True)
    # Many-to-one
    product_category = models.ForeignKey(Category, on_delete=models.CASCADE, null=True, blank=True)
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

class Contact(models.Model):
    contact_name = models.CharField(max_length=200)
    contact_surname = models.CharField(max_length=200)
    contact_email = models.EmailField()
    contact_comment = models.TextField()

    def __str__(self):
        return f"{self.contact_name} {self.contact_surname}"
    
    

class Reservation(models.Model):
    name = models.CharField(max_length=100)
    surname = models.CharField(max_length=100)
    email = models.EmailField()
    number_of_person = models.PositiveIntegerField()
    reservation_date = models.DateField()
    reservation_time = models.TimeField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} {self.surname} - {self.reservation_date}"