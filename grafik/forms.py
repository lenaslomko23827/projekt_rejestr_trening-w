from django import forms

from .models import Training, Trainer


class TrainingForm(forms.ModelForm):

    class Meta:
        model = Training

        fields = [
            "title",
            "trainer",
            "date",
            "category",
            "available",
            "description",
        ]
        labels = {
            "title": "Tytuł",
            "trainer": "Trener",
            "date": "Data i godzina",
            "category": "Kategoria",
            "available": "Dostępny",
            "description": "Opis",
        }
        widgets = {
            "date": forms.DateTimeInput(
                attrs={
                    "type": "datetime-local",
                },
                format="%Y-%m-%dT%H:%M",
            ),
    
            "title": forms.TextInput(
                attrs={
                    "class": "form-control",
                }
            ),

            "category": forms.TextInput(
                attrs={
                    "class": "form-control",
                }
            ),

            "description": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "rows": 5,
                }
            ),
        }

class TrainerForm(forms.ModelForm):

    class Meta:
        model = Trainer

        fields = [
            "first_name",
            "last_name",
        ]

        labels = {
            "first_name": "Imię",
            "last_name": "Nazwisko",
        }
                