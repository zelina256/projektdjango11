from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="homePage"),
    path("about/", views.about, name="aboutPage"),
    path("contact/", views.contact, name="contactPage"),
    path("products/", views.products, name="productsPage"),
    path("product/<slug>/", views.detailProduct, name="detailProductPage")
]