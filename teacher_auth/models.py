from django.db import models
import hashlib
# Create your models here.

class TeacherPortal(models.Model):
    username = models.CharField(max_length=150, unique=True)
    password = models.CharField(max_length=260)
    c_password = models.CharField(max_length=260)
    email = models.EmailField(unique=True)
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)

    def set_password(self, rawpassword):
        self.password = hashlib.sha256(rawpassword.encode()).hexdigest()
        self.c_password = hashlib.sha256(rawpassword.encode()).hexdigest()

    def check_password(self, rawpassword):
        return self.password == hashlib.sha256(rawpassword.encode()).hexdigest() and self.c_password == hashlib.sha256(rawpassword.encode()).hexdigest()
    

    def __str__(self):
        return self.username
