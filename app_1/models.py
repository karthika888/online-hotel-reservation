from django.db import models

# Create your models here.

class RoomCategory(models.Model):
    name=models.CharField(max_length=50)
    base_price=models.DecimalField(max_digits=10,decimal_places=2)

    def __str__(self):
        return self.name

class Room(models.Model):
    room_number=models.CharField(max_length=5,unique=True)
    category=models.ForeignKey(RoomCategory,on_delete=models.CASCADE)
    is_available=models.BooleanField(default=True)

    def __str__(self):
        return self.room_number

class Reservation(models.Model):
    room=models.ForeignKey(Room,on_delete=models.CASCADE)
    start_date=models.DateField()
    end_date=models.DateField()
    customer_name=models.CharField(max_length=100)
    total_price=models.DecimalField(max_digits=10,decimal_places=2)

    def __str__(self):
        return self.room.room_number

class SpecialRate(models.Model):
    room_category=models.ForeignKey(RoomCategory,on_delete=models.CASCADE)
    start_date=models.DateField()
    end_date=models.DateField()
    rate_multiplier=models.DecimalField(max_digits=5,decimal_places=3)









