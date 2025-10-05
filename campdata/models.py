from django.db import models
from django.contrib.auth.models import AbstractUser

# جدول المستخدمين
class User(AbstractUser):
    user_id = models.BigAutoField(primary_key=True)
    ROLE_CHOICES = (
        ('admin', 'Admin'),
        ('user', 'User'),
    )
    role = models.CharField(max_length=20, choices=ROLE_CHOICES)
    # username, password, email موجودة في AbstractUser

# جدول السكن
class Housing(models.Model):
    housing_id = models.BigAutoField(primary_key=True)
    HOUSING_TYPE_CHOICES = (
        ('tent', 'Tent'),
        ('apartment', 'Apartment'),
        
    )
    housing_type = models.CharField(max_length=20, choices=HOUSING_TYPE_CHOICES)
    loaction_description = models.CharField(max_length=255)  # حسب الصورة

# جدول العائلات
class Family(models.Model):
    family_id = models.BigAutoField(primary_key=True)
    head_name = models.CharField(max_length=255)
    head_age = models.IntegerField()
    head_job = models.CharField(max_length=255)
    family_identifier = models.CharField(max_length=100, unique=True)
    housing = models.ForeignKey(Housing, on_delete=models.SET_NULL, null=True, db_column='housing_id', related_name='families')

# جدول الأفراد
class Individual(models.Model):
    individuals_id = models.BigAutoField(primary_key=True)
    GENDER_CHOICES = (
        ('male', 'Male'),
        ('female', 'Female'),
    )
    name = models.CharField(max_length=255)
    age = models.IntegerField()
    gender = models.CharField(max_length=10, choices=GENDER_CHOICES)
    health = models.CharField(max_length=255)
    family = models.ForeignKey(Family, on_delete=models.CASCADE, db_column='family_id', related_name='individuals')