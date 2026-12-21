from django.shortcuts import render


def home(request):
    return render(request, "grafik/home.html")


def training_list(request):
    trainings = [
        {
            "title": "Trening 1",
            "date": "Poniedziałek 14.12",
            "trainer": "Aneta Kowalska",
            "available": True
        },
        {
            "title": "Trening 2",
            "date": "Poniedziałek 14.12",
            "trainer": "Tomasz Wiśniewski",
            "available": False
        },
        {
            "title": "Trening 3",
            "date": "Wtorek 15.12",
            "trainer": "Karolina Mazurska",
            "available": True
        }
    ]

    context = {
        "trainings": trainings
    }

    return render(
        request,
        "grafik/training_list.html",
        context,
    )

def trainer_list(request):
    return render(
        request,
        "grafik/trainer_list.html",
    )

def contact(request):
    return render(
        request,
        "grafik/contact.html",
    )