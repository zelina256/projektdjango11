from decimal import Decimal, InvalidOperation
from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Q
from django.contrib import auth
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError
from django.core.validators import validate_email
from django.utils.text import slugify
from .models import *
from .forms import ReservationForm, ReservationModelForm
from django.contrib import messages
# Create your views here.
def home(request):
    categories = Category.objects.all()
    context  = {"categories":categories}
    return render(request, "home.html", context)
def about(request):
    categories = Category.objects.all()
    context  = {"categories":categories}
    return render(request, "about.html", context)

def contact(request):
    categories = Category.objects.all()
    context  = {"categories":categories}
    if request.method == "POST":
        # Marrja e info nga input per tek view
        firstname = request.POST["firstname"]
        lastname = request.POST["lastname"]
        email = request.POST["email"]
        comment = request.POST["comment"]
        if not firstname or not lastname or not email or not comment:
            messages.error(request, "Fill all the form fields")
        else:
            # Kalimi dhe ruajta e informacionit tek modeli
            Contact(
                contact_name = firstname,
                    contact_surname =lastname,
                    contact_email =email,
                    contact_comment =comment,
            ).save()
            messages.success(request, f"Thank you {firstname} {lastname}")
    return render(request, "contact.html", context)


def products(request):
    allProducts = Product.objects.all()
    categories = Category.objects.all()
    context = {"allProducts":allProducts,"categories":categories}
    return render(request, "products.html", context)

def detailProduct(request, slug):
    infoProduct = Product.objects.get(product_slug=slug)
    categories = Category.objects.all()
    context = {"infoProduct":infoProduct,"categories":categories}
    return render(request, "detailProduct.html", context)

def detailCategory(request, id):
    infoCategory = Category.objects.get(pk=id)
    categories = Category.objects.all()
    categoryProducts = Product.objects.filter(product_category=infoCategory)
    context = {"infoCategory":infoCategory,"categories":categories,
                "categoryProducts":categoryProducts}
    return render(request, "category.html", context)


def search(request):
    allCategory = Category.objects.all()
    products = Product.objects.all()
    search_query = request.GET.get("q", "").strip()
    if search_query:
        products = products.filter(
            Q(product_name__icontains=search_query)
            | Q(product_desc__icontains=search_query)
        )
    context = {
        "products": products,

        "search_query": search_query,
    }
    return render(request, "search_results.html", context)


def reservation_view(request):
    categories= Category.objects.all()
    form = ReservationForm(request.POST or None)
    if request.method == "POST":
        if form.is_valid():
            model_form = ReservationModelForm(request.POST)
            if model_form.is_valid():
                model_form.save()
                messages.success(
                    request, "Your reservation request was submitted successfully."
                )
                return redirect("reservationPage")

        messages.error(request, "Please correct the highlighted fields and try again.")

    return render(
        request,
        "reservation.html",
        {"form": form, "categories": categories,},
    )


# AUTH
# funksioni i regjistrimit
def register(request):
    categories= Category.objects.all()
    # Elemente per te ruajtuar gabimet dhe te dhenat e ruajtuara sakte
    context = {
        "errors": {},
        "form_data": {},
        "categories": categories,
    }
    # .strip() per te hequr hapesirat boshe nga fillimi dhe fundi i stringut
    if request.method == "POST":
        firstName = request.POST["firstName"].strip()
        lastName = request.POST["lastName"].strip()
        userName = request.POST["username"].strip()
        email = request.POST["email"].strip()
        password = request.POST["password"]
        confirm_password = request.POST["repassword"]

        errors = {}
        # Ruajtja e te dhenave te plotesuara ne menyre te sakte per ti shfaqur perseri ne formen
        # nese ka gabime
        context["form_data"] = {
            "firstName": firstName,
            "lastName": lastName,
            "username": userName,
            "email": email,
        }
        # Kontrolli i fushave
        if firstName == "":
            errors["firstName"] = "First name is required."

        if lastName == "":
            errors["lastName"] = "Last name is required."
        # Kontrolli i fushes dhe nese username ekziston ne databaze
        if userName == "":
            errors["username"] = "Username is required."
            # __iexact => ben kerkimin case-insensitive
            # exists() => kontrollon nese ekziston ndonje objekt qe ploteson kushtin
        elif User.objects.filter(username__iexact=userName).exists():
            errors["username"] = "This username is already taken."

        if email == "":
            errors["email"] = "Email is required."
        else:
            # Validimi i email
            try:
                validate_email(email)
            except ValidationError:
                errors["email"] = "Enter a valid email address."
            # Kontrolli nese email ekziston ne databaze, por vetem nese email eshte valid
            if (
                "email" not in errors
                and User.objects.filter(email__iexact=email).exists()
            ):
                errors["email"] = "This email is already registered."
        # Validimi i password
        if password == "":
            errors["password"] = "Password is required."
        else:
            try:
                validate_password(password)
            except ValidationError as e:
                errors["password"] = " ".join(e.messages)

        if confirm_password == "":
            errors["repassword"] = "Confirm password is required."
        elif password != "" and password != confirm_password:
            errors["repassword"] = "Passwords do not match."
        # Nese nuk ka gabimi do te behet regjistrimi
        # Ruajtja e informacioneve ne modelin User te djangos
        if not errors:
            User.objects.create_user(
                first_name=firstName,
                last_name=lastName,
                email=email,
                username=userName,
                password=password,
            )
            messages.success(request, "Registration successful. Please log in.")
            return redirect("/login/")

        context["errors"] = errors

    return render(request, "register.html", context)


# Funksioni i log-in
def logIn(request):
    categories= Category.objects.all()
    if request.method == "POST":
        username_input = request.POST["username"]
        password = request.POST["password"]
        user = auth.authenticate(username=username_input, password=password)
        if user is not None:
            auth.login(request, user)
            return redirect("/")
        else:
            return redirect("/register/")
    else:
        return render(
            request,
            "login.html",
            {"categories": categories},
        )


# funksioni i log-out
def logOut(request):
    # logout funksion i djangos per te bere log-out, duke fshire session
    auth.logout(request)
    return redirect("../login/")


# Funskion i djangos per te kontrolluar nese user eshte loguar
@login_required(login_url="../login/")
def accessPage(request):
    categories = Category.objects.all()
    products = Product.objects.select_related("product_category").all()
    errors = {}
    form_data = {}
    # Krijimi i produktit nese nuk do te perdorjej admin i djangos
    if request.method == "POST":
        product_name = request.POST.get("product_name", "").strip()
        product_desc = request.POST.get("product_desc", "").strip()
        product_price_raw = request.POST.get("product_price", "").strip()
        product_category_id = request.POST.get("product_category", "").strip()
        product_image = request.FILES.get("product_image")

        form_data = {
            "product_name": product_name,
            "product_desc": product_desc,
            "product_price": product_price_raw,
            "product_category": product_category_id,
        }

        if product_name == "":
            errors["product_name"] = "Product name is required."

        product_price = None
        if product_price_raw != "":
            try:
                product_price = Decimal(product_price_raw)
                if product_price < 0 or product_price > Decimal("999.99"):
                    errors["product_price"] = "Price must be between 0 and 999.99."
            except InvalidOperation:
                errors["product_price"] = "Enter a valid price."

        if not product_image:
            errors["product_image"] = "Product image is required."

        selected_category = None
        if product_category_id != "":
            selected_category = Category.objects.filter(pk=product_category_id).first()
            if not selected_category:
                errors["product_category"] = "Selected category is invalid."

        if not errors:
            # Slug unik per URL-ne e detajeve te produktit
            base_slug = slugify(product_name) or "product"
            product_slug = base_slug
            counter = 2
            while Product.objects.filter(product_slug=product_slug).exists():
                product_slug = f"{base_slug}-{counter}"
                counter += 1

            Product.objects.create(
                product_slug=product_slug,
                product_name=product_name,
                product_desc=product_desc,
                product_image=product_image,
                product_price=product_price,
                product_category=selected_category,
            )

            messages.success(request, "Product created successfully.")
            return redirect("/access/")

    context = {
        "allCategory": categories,
        "categories": categories,
        "products": products,
        "errors": errors,
        "form_data": form_data,
    }

    return render(request, "accessPage.html", context)


@login_required(login_url="../login/")
def editProduct(request, id):
    categories = Category.objects.all()
    product = get_object_or_404(Product, pk=id)
    errors = {}
    form_data = {
        "product_name": product.product_name or "",
        "product_desc": product.product_desc or "",
        "product_price": (
            product.product_price if product.product_price is not None else ""
        ),
        "product_category": (
            str(product.product_category.pk) if product.product_category else ""
        ),
    }

    if request.method == "POST":
        product_name = request.POST.get("product_name", "").strip()
        product_desc = request.POST.get("product_desc", "").strip()
        product_price_raw = request.POST.get("product_price", "").strip()
        product_category_id = request.POST.get("product_category", "").strip()
        product_image = request.FILES.get("product_image")
        form_data = {
            "product_name": product_name,
            "product_desc": product_desc,
            "product_price": product_price_raw,
            "product_category": product_category_id,
        }

        if product_name == "":
            errors["product_name"] = "Product name is required."

        product_price = None
        if product_price_raw != "":
            try:
                product_price = Decimal(product_price_raw)
                if product_price < 0 or product_price > Decimal("999.99"):
                    errors["product_price"] = "Price must be between 0 and 999.99."
            except InvalidOperation:
                errors["product_price"] = "Enter a valid price."

        selected_category = None
        if product_category_id != "":
            selected_category = Category.objects.filter(pk=product_category_id).first()
            if not selected_category:
                errors["product_category"] = "Selected category is invalid."

        if not errors:
            product.product_name = product_name
            product.product_desc = product_desc
            product.product_price = product_price
            product.product_category = selected_category
            if product_image:
                product.product_image = product_image
            product.save()
            messages.success(request, "Product updated successfully.")
            return redirect("/access/")

    context = {
        "allCategory": categories,
        "categories": categories,
        "product": product,
        "errors": errors,
        "form_data": form_data,
    }
    return render(request, "editProduct.html", context)


@login_required(login_url="../login/")
def deleteProduct(request, id):
    if request.method == "POST":
        product = get_object_or_404(Product, pk=id)
        product.delete()
        messages.success(request, "Product deleted successfully.")
    return redirect("/access/")