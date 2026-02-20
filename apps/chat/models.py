from django.db import models
from django.contrib.auth.models import User

# Create your models here.

class message(models.Model):
    sender = models.ForeignKey(User,on_delete=models.CASCADE,related_name="sender_name")
    reciver = models.ForeignKey(User,on_delete=models.CASCADE,related_name="reciver_name")
    content = models.TextField()
    timestem = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.sender}- {self.reciver}"
    