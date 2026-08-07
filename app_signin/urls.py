from django.urls import path
from . import views



urlpatterns = [
    path(route="", view=views.sign_in.as_view(), name="registration_page"),
    path(route="main-page/", view=views.main_page, name="main_page"),

]