from django.shortcuts import get_object_or_404, redirect, render
from .models import Training, Trainer
from .forms import TrainingForm, TrainerForm
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required, permission_required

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

@login_required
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

@login_required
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
@login_required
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
@login_required
@permission_required(
    "grafik.add_training",
    raise_exception=True,
)
@login_required
@permission_required("grafik.add_training", raise_exception=True)
def training_add(request):

    if request.method == "POST":
        form = TrainingForm(
            request.POST,
        )

        if form.is_valid():
            training = form.save()

            return redirect(
                "training_detail",
                training_id=training.id,
            )

    else:
        form = TrainingForm()

    context = {
        "form": form,
    }

    return render(
        request,
        "grafik/training_form.html",
        context,
    )
    
@login_required
@permission_required("grafik.add_trainer", raise_exception=True)
def trainer_add(request):

    if request.method == "POST":
        form = TrainerForm(
            request.POST,
        )

        if form.is_valid():
            trainer = form.save()

            return redirect(
                "trainer_detail",
                trainer_id=trainer.id,
            )

    else:
        form = TrainerForm()

    context = {
        "form": form,
    }

    return render(
        request,
        "grafik/trainer_form.html",
        context,
    )

@login_required
@permission_required("grafik.change_training", raise_exception=True)
def training_edit(request, training_id):
    training = get_object_or_404(
        Training,
        id=training_id,
    )

    if request.method == "POST":
        form = TrainingForm(
            request.POST,
            instance=training,
        )

        if form.is_valid():
            form.save()

            return redirect(
                "training_detail",
                training_id=training.id,
            )

    else:
        form = TrainingForm(
            instance=training,
        )

    context = {
        "form": form,
        "training": training,
    }

    return render(
        request,
        "grafik/training_form.html",
        context,
    )

@login_required
@permission_required("grafik.delete_training", raise_exception=True)
def training_delete(request, training_id):
    training = get_object_or_404(
        Training,
        id=training_id,
    )

    if request.method == "POST":
        training.delete()

        return redirect(
            "training_list",
        )

    context = {
        "training": training,
    }

    return render(
        request,
        "grafik/training_confirm_delete.html",
        context,
    )

@login_required
@permission_required("grafik.change_trainer", raise_exception=True)
def trainer_edit(request, trainer_id):
    trainer = get_object_or_404(
        Trainer,
        id=trainer_id,
    )

    if request.method == "POST":
        form = TrainerForm(
            request.POST,
            instance=trainer,
        )

        if form.is_valid():
            form.save()

            return redirect(
                "trainer_detail",
                trainer_id=trainer.id,
            )

    else:
        form = TrainerForm(
            instance=trainer,
        )

    context = {
        "form": form,
        "trainer": trainer,
    }

    return render(
        request,
        "grafik/trainer_form.html",
        context,
    )
@login_required
@permission_required(
    ("grafik.delete_trainer",),
    raise_exception=True,
)
def trainer_delete(request, trainer_id):
    trainer = get_object_or_404(
        Trainer,
        id=trainer_id,
    )

    if request.method == "POST":
        trainer.delete()

        return redirect(
            "trainer_list",
        )

    context = {
        "trainer": trainer,
    }

    return render(
        request,
        "grafik/trainer_confirm_delete.html",
        context,
    )
@login_required
@permission_required("auth.add_user", raise_exception=True)
def register(request):
    if request.method == "POST":
        form = UserCreationForm(
            request.POST,
        )

        if form.is_valid():
            form.save()

            return redirect(
                "home",
            )

    else:
        form = UserCreationForm()

    context = {
        "form": form,
    }

    return render(
        request,
        "registration/register.html",
        context,
    )