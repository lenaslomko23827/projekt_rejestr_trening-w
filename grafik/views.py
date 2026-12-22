from django.shortcuts import get_object_or_404, render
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
    trainings = Training.objects.all().order_by(
        "title",
    )

    query = request.GET.get(
        "query",
        "",
    )

    available_filter = request.GET.get(
        "available",
        "",
    )

    if query:
        trainings = trainings.filter(
            title__icontains=query,
        )

    if available_filter == "yes":
        trainings = trainings.filter(
            available=True,
        )

    elif available_filter == "no":
        trainings = trainings.filter(
            available=False,
        )

    context = {
        "trainings": trainings,
        "query": query,
        "available_filter": available_filter,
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

def training_detail(request, training_id):
    training = get_object_or_404(
        Training,
        id=training_id,
    )

    context = {
        "training": training,
    }

    return render(
        request,
        "grafik/training_detail.html",
        context,
    )

def trainer_detail(request, trainer_id):
    trainer = get_object_or_404(
        Trainer,
        id=trainer_id,
    )

    context = {
        "trainer": trainer,
    }

    return render(
        request,
        "grafik/trainer_detail.html",
        context,
    )