from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="homePage"),
    path("about/", views.about, name="aboutPage"),
    path("contact/", views.contact, name="contactPage"),
    path("products/", views.products, name="productsPage"),
    path("product/<slug>/", views.detailProduct, name="detailProductPage"),
    path("category/<id>/", views.detailCategory, name="detailCategoryPage"),
    path("reservation/", views.reservation_view, name="reservationPage"),
    path("search/", views.search, name="searchProductsPage"),
        # AUTH
    path("register/", views.register, name="registerPage"),
    path("login/", views.logIn, name="loginPage"),
    path("logout/", views.logOut, name="logout"),
    path("access/", views.accessPage, name="accessPage"),
    path("access/edit-product/<id>/", views.editProduct, name="editProductPage"),
    path("access/delete-product/<id>/", views.deleteProduct, name="deleteProductPage"),
]