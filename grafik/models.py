from django.db import models

class Trainer(models.Model):
    first_name = models.CharField(
        max_length=100,
    )

    last_name = models.CharField(
        max_length=100,
    )

    def __str__(self):
        return f"{self.first_name} {self.last_name}"

class Training(models.Model):
    title = models.CharField(
        max_length=200,
    )

    trainer = models.ForeignKey(
        Trainer,
        on_delete=models.CASCADE,
        related_name="trainings",
    )

    date = models.DateTimeField()

    category = models.CharField(
        max_length=100,
        blank=True,
    )

    available = models.BooleanField(
        default=True,
    )

    description = models.TextField(
        blank=True,
    )

    def __str__(self):
        return self.title