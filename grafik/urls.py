from django.urls import path

from . import views


urlpatterns = [
    path("", views.home, name="home"),
    path("trainings/", views.training_list, name="training_list"),
    path("trainers/", views.trainer_list, name="trainer_list"),
    path("contact/", views.contact, name="contact"),
]