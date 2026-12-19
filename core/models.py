
from django.db import models


class Student(models.Model):

    GENDER_CHOICES = [
        ('Male', 'Male'),
        ('Female', 'Female'),
    ]

    admission_number = models.CharField(
        max_length=30,
        unique=True
    )

    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)

    gender = models.CharField(
        max_length=10,
        choices=GENDER_CHOICES
    )

    date_of_birth = models.DateField()

    class_name = models.CharField(max_length=100)

    guardian_name = models.CharField(max_length=150)
    guardian_phone = models.CharField(max_length=20)

    address = models.TextField()

    date_registered = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name} ({self.admission_number})"


class SchoolClass(models.Model):

    name = models.CharField(max_length=100, unique=True)

    description = models.TextField(blank=True)

    date_created = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class ClassArm(models.Model):

    school_class = models.ForeignKey(
        SchoolClass,
        on_delete=models.CASCADE,
        related_name='arms'
    )

    name = models.CharField(max_length=50)

    date_created = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('school_class', 'name')
        ordering = ['school_class__name', 'name']

    def __str__(self):
        return f"{self.school_class.name} - {self.name}"
