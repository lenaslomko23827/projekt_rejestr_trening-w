from django.contrib import admin

from .models import Trainer, Training


@admin.register(Trainer)
class TrainerAdmin(admin.ModelAdmin):
    list_display = (
        "first_name",
        "last_name",
    )


@admin.register(Training)
class TrainingAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "trainer",
        "date",
        "available",
    )