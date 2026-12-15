from django.shortcuts import render
from .models import *
# Create your views here.
def home(request):
    return render(request, "home.html")
def about(request):
    return render(request, "about.html")
def contact(request):
    return render(request, "contact.html")
def products(request):
    allProducts = Product.objects.all()
    context = {"allProducts":allProducts}
    return render(request, "products.html", context)