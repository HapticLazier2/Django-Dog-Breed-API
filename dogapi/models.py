from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models

ONE_TO_FIVE = [MinValueValidator(1), MaxValueValidator(5)]


class Breed(models.Model):
    SIZE_CHOICES = [
        ("Tiny", "Tiny"),
        ("Small", "Small"),
        ("Medium", "Medium"),
        ("Large", "Large"),
    ]

    name = models.CharField(max_length=100)
    size = models.CharField(max_length=10, choices=SIZE_CHOICES)
    friendliness = models.IntegerField(validators=ONE_TO_FIVE)
    trainability = models.IntegerField(validators=ONE_TO_FIVE)
    sheddingamount = models.IntegerField(validators=ONE_TO_FIVE)
    exerciseneeds = models.IntegerField(validators=ONE_TO_FIVE)

    def __str__(self):
        return self.name


class Dog(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField(validators=[MinValueValidator(0)])
    breed = models.ForeignKey(Breed, on_delete=models.CASCADE, related_name="dogs")
    gender = models.CharField(max_length=20)
    color = models.CharField(max_length=50)
    favoritefood = models.CharField(max_length=100)
    favoritetoy = models.CharField(max_length=100)

    def __str__(self):
        return self.name