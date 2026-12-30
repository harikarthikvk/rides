from django.db import models
from django.contrib.auth.models import AbstractUser
from django.utils import timezone

class HostelChoices(models.TextChoices):
        KR = "KR", "Krishna Bhawan"
        GN = "GN", "Gandhi Bhawan"
        SK = "SK", "Shankar Bhawan"
        VY = "VY", "Vyas Bhawan"
        RM = "RM", "Ram Bhawan"
        BU = "BU", "Budh Bhawan"
        MA = "MA", "Malviya Bhawan"
        RP = "RP", "Rana Pratap Bhawan"
        AK = "AK", "Ashok Bhawan"
        VK = "VK", "Vishwakarma Bhawan"
        BG = "BG", "Bhagirath Bhawan"
        ME = "ME", "Meera Bhawan"
        SR = "SR", "Srinivasa Ramanujan Bhawan"
        CVR = "CVR", "CV Raman Bhawan"
        MSA = "MSA", "MSA Bhawan"

class User(AbstractUser):
    pass

class Student(models.Model):
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name="student"
    )
    phone = models.CharField(max_length=10)
    hostel = models.CharField(
        max_length=3,
        choices=HostelChoices.choices
    )    
    admission_year = models.PositiveIntegerField()
    def save(self, *args, **kwargs):
        self.admission_year = int(self.user.email[1:5])
        
        super().save(*args, **kwargs)

    @property
    def current_year(self):
        today = timezone.localdate()
        academic_year = today.year if today.month >= 8 else today.year - 1
        return academic_year - self.admission_year + 1

    def __str__(self):
        return self.user.email