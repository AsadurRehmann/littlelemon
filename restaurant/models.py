from django.db import models

class Booking(models.Model):
    first_name = models.CharField(max_length=200)    
    last_name = models.CharField(max_length=200)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    date = models.DateField()
    time = models.TimeField()
    guest_number = models.IntegerField()
    occasion = models.CharField(max_length=100, choices=[
        ('Birthday', 'Birthday'),
        ('Anniversary', 'Anniversary'),
        ('Date', 'Date'),
        ('Business', 'Business'),
        ('Other', 'Other'),
    ], default='Birthday')
    comment = models.CharField(max_length=1000, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name} - {self.date} {self.time}"

    class Meta:
        ordering = ['-created_at']


class Menu(models.Model):
    name = models.CharField(max_length=200)
    price = models.IntegerField(null=False)
    description = models.TextField(blank=True)
    category = models.CharField(max_length=100, blank=True)
    
    def __str__(self):
        return self.name