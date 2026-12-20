from django.http import HttpResponse


def home(request):
    return HttpResponse(
        "<h1>Rejestr treningów jeździeckich</h1>"
        "<p>Aplikacja Django działa poprawnie.</p>"
        '<p><a href="/books/">Przejdź do treningów</a></p>'
    )


def training_list(request):
    return HttpResponse(
        "<h1>Lista treningów</h1>"
        "<ul>"
        "<li>Poniedziałek 14.12 - ANteka Kowalska</li>"
        "<li>Poniedziałek 14.12 - Tomasz Wiśniewski</li>"
        "<li>Wtorek 15.12 - Karolina Mazurska</li>"
        "</ul>"
        '<p><a href="/">Powrót</a></p>'
    )
# Create your views here.
