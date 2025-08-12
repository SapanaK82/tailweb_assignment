from django.db import models
from teacher_auth.models import TeacherPortal
from django.core.validators import MaxValueValidator, MinValueValidator
# Create your models here.


class StudentDetails(models.Model):
    teacher = models.ForeignKey(TeacherPortal, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    subject = models.CharField(max_length=100)
    marks = models.IntegerField(default=0, validators=[MaxValueValidator(100), MinValueValidator(0)])

    class Meta:
        unique_together = ('teacher', 'name', 'subject') 

    def __str__(self):
        return f'{self.name} + - + {self.subject}'
    

class AuditLog(models.Model):
    updated_by = models.ForeignKey(TeacherPortal, on_delete=models.CASCADE )
    student = models.ForeignKey(StudentDetails, on_delete=models.CASCADE)
    old_marks = models.IntegerField(null=True, blank=True, validators=[MaxValueValidator(100), MinValueValidator(0)])
    new_marks = models.IntegerField(null=True, blank=True, validators=[MaxValueValidator(100), MinValueValidator(0)])
    changed_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'Student Name: {self.old_marks} -> {self.new_marks}'
    