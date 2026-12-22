from django import forms
from .models import Reservation


class ReservationForm(forms.Form):
    name = forms.CharField(
        max_length=100,
        required=True,
        error_messages={"required": "Please enter your name."},
        widget=forms.TextInput(attrs={"class": "form-control", "placeholder": "Name"}),
    )
    surname = forms.CharField(
        max_length=100,
        required=True,
        error_messages={"required": "Please enter your surname."},
        widget=forms.TextInput(attrs={"class": "form-control", "placeholder": "Surname"}),
    )
    email = forms.EmailField(
        required=True,
        error_messages={
            "required": "Please enter your email address.",
            "invalid": "Enter a valid email address.",
        },
        widget=forms.EmailInput(attrs={"class": "form-control", "placeholder": "Email"}),
    )
    number_of_person = forms.IntegerField(
        min_value=1,
        required=True,
        error_messages={
            "required": "Please specify the number of people.",
            "invalid": "Number of people must be a whole number.",
            "min_value": "At least 1 person is required.",
        },
        widget=forms.NumberInput(attrs={"class": "form-control", "placeholder": "Number of people"}),
    )
    reservation_date = forms.DateField(
        required=True,
        error_messages={
            "required": "Please choose the reservation date.",
            "invalid": "Enter a valid date.",
        },
        widget=forms.DateInput(attrs={"class": "form-control", "type": "date"}),
    )
    reservation_time = forms.TimeField(
        required=True,
        error_messages={
            "required": "Please choose the reservation time.",
            "invalid": "Enter a valid time.",
        },
        widget=forms.TimeInput(attrs={"class": "form-control", "type": "time"}),
    )


class ReservationModelForm(forms.ModelForm):
    class Meta:
        model = Reservation
        fields = [
            "name",
            "surname",
            "email",
            "number_of_person",
            "reservation_date",
            "reservation_time",
        ]
        widgets = {
            "name": forms.TextInput(attrs={"class": "form-control", "placeholder": "Name"}),
            "surname": forms.TextInput(attrs={"class": "form-control", "placeholder": "Surname"}),
            "email": forms.EmailInput(attrs={"class": "form-control", "placeholder": "Email"}),
            "number_of_person": forms.NumberInput(attrs={"class": "form-control", "placeholder": "Number of people"}),
            "reservation_date": forms.DateInput(attrs={"class": "form-control", "type": "date"}),
            "reservation_time": forms.TimeInput(attrs={"class": "form-control", "type": "time"}),
        }
        error_messages = {
            "name": {"required": "Please enter your name."},
            "surname": {"required": "Please enter your surname."},
            "email": {
                "required": "Please enter your email address.",
                "invalid": "Enter a valid email address.",
            },
            "number_of_person": {
                "required": "Please specify the number of people.",
                "invalid": "Number of people must be a whole number.",
                "min_value": "At least 1 person is required.",
            },
            "reservation_date": {"required": "Please choose the reservation date."},
            "reservation_time": {"required": "Please choose the reservation time."},
        }