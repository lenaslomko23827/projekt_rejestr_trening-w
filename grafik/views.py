from django.shortcuts import render
from .models import Training, Trainer

def home(request):
    context = {
        "trainings_count": Training.objects.count(),
        "trainers_count": Trainer.objects.count(),
    }

    return render(
        request,
        "grafik/home.html",
        context,
    )


def training_list(request):
    trainings = Training.objects.all()

    context = {
        "trainings": trainings,
    }

    return render(
        request,
        "grafik/training_list.html",
        context,
    )

def trainer_list(request):
    trainers = Trainer.objects.all()

    context = {
        "trainers": trainers,
    }

    return render(
        request,
        "grafik/trainer_list.html",
        context,
    )

def contact(request):
    return render(
        request,
        "grafik/contact.html",
    )