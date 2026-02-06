from django.db import models
from django.contrib.auth.models import User

# Blood Availability Model
class BloodAvailability(models.Model):
    BLOOD_GROUPS = [
        ('O+', 'O+'),
        ('O-', 'O-'),
        ('A+', 'A+'),
        ('A-', 'A-'),
        ('B+', 'B+'),
        ('B-', 'B-'),
        ('AB+', 'AB+'),
        ('AB-', 'AB-'),
    ]
    CITIES = [
        ('delhi', 'Delhi'),
        ('mumbai', 'Mumbai'),
        ('bangalore', 'Bangalore'),
    ]
    
    blood_group = models.CharField(max_length=3, choices=BLOOD_GROUPS)
    units = models.IntegerField(default=0)
    city = models.CharField(max_length=20, choices=CITIES)
    last_updated = models.DateTimeField(auto_now=True)
    
    class Meta:
        unique_together = ('blood_group', 'city')
        verbose_name_plural = "Blood Availabilities"
    
    def __str__(self):
        return f"{self.blood_group} - {self.city} ({self.units} units)"


# Campaign Model
class Campaign(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    date = models.CharField(max_length=20)
    place = models.CharField(max_length=200)
    tag = models.CharField(max_length=50)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.title


# Blood Request Model
class BloodRequest(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    blood_group = models.CharField(max_length=3, choices=BloodAvailability.BLOOD_GROUPS)
    units = models.IntegerField()
    city = models.CharField(max_length=20, choices=BloodAvailability.CITIES)
    reason = models.TextField()
    status = models.CharField(max_length=20, default='pending', choices=[
        ('pending', 'Pending'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
    ])
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.blood_group} - {self.units} units ({self.status})"


# Donor Registration Model
class Donor(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    blood_group = models.CharField(max_length=3, choices=BloodAvailability.BLOOD_GROUPS)
    phone = models.CharField(max_length=20)
    address = models.TextField()
    last_donation = models.DateField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.user.first_name} - {self.blood_group}"
