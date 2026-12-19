from django.db import models


class Student(models.Model):
    full_name = models.CharField(max_length=120)
    email = models.EmailField(unique=True)
    course = models.CharField(max_length=100)
    year = models.PositiveSmallIntegerField(default=1)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.full_name