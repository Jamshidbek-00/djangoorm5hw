from django.db import models

# Create your models here.

class Muallif(models.Model):
    ism = models.CharField(max_length=100)
    tugilgan_yil = models.IntegerField()

    def __str__(self):
        return self.ism


class Kitob(models.Model):
    nomi = models.CharField(max_length=200)
    yil = models.IntegerField()
    muallif = models.ForeignKey(Muallif, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.nomi} ({self.muallif.ism})"