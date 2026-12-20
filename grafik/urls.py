from django.urls import path

from . import views


urlpatterns = [
    path("", views.home, name="home"),
    path("trainings/", views.training_list, name="training_list"),
]