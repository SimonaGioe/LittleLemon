from django.db import models


class Booking(models.Model):
    name = models.CharField(max_length=120)
    reservation_date = models.DateField()
    reservation_slot = models.IntegerField()

    class Meta:
        unique_together = ('reservation_date', 'reservation_slot')
        ordering = ['reservation_date', 'reservation_slot']

    def __str__(self):
        return f'{self.name} {self.reservation_date} @ {self.reservation_slot}:00'
