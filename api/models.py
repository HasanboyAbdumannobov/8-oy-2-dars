from django.db import models


class Brand(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Automobile(models.Model):
    brand = models.ForeignKey(Brand, on_delete=models.CASCADE, related_name='automobiles')
    model_name = models.CharField(max_length=100)
    year = models.IntegerField()
    price = models.DecimalField(max_digits=12, decimal_places=2)

    def __str__(self):
        return f"{self.brand.name} {self.model_name}"