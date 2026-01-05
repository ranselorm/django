from django.db import models

# Create your models here.

class Tour(models.Model):
    origin_country = models.CharField(max_length=64)
    destination_country = models.CharField(max_length=64)
    number_of_nights = models.IntegerField()
    price = models.DecimalField(max_digits=10, decimal_places=2 )

    # String representation of the Tour model
    def __str__(self):
        return f"{self.origin_country} to {self.destination_country} for {self.number_of_nights} nights at ${self.price}"