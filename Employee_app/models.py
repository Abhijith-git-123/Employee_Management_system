from django.db import models

from django.contrib.auth import get_user_model

User = get_user_model()

# Create your models here.

class FormTemplate(models.Model):
    name = models.CharField(max_length=100)
    schema = models.TextField()

    created_by = models.ForeignKey(User, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class Employee(models.Model):
    form = models.ForeignKey(FormTemplate,on_delete=models.SET_NULL,null=True)
    data = models.TextField()

    created_by = models.ForeignKey(User, on_delete=models.SET_NULL,null = True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.data
