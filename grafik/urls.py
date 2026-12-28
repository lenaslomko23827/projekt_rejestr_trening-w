from django.urls import path

from . import views


urlpatterns = [
    path(
    "trainings/<int:training_id>/",
    views.training_detail,
    name="training_detail",),
    path("", views.home, name="home"),
    path("trainings/", views.training_list, name="training_list"),
    path("trainers/", views.trainer_list, name="trainer_list"),
    path("contact/", views.contact, name="contact"),
    path("trainings/add/", views.training_add, name="training_add"),
    path("trainers/add/", views.trainer_add, name="trainer_add"),
    path("trainers/<int:trainer_id>/", views.trainer_detail, name="trainer_detail"),
    path("trainings/<int:training_id>/edit/", views.training_edit,name="training_edit"),
    path("trainings/<int:training_id>/delete/", views.training_delete, name="training_delete"),
    path("trainers/<int:trainer_id>/edit/",views.trainer_edit,name="trainer_edit"),
    path("trainers/<int:trainer_id>/delete/",views.trainer_delete,name="trainer_delete"),
]