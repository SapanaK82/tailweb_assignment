from django.urls import path
from .views import add_student_view, show_student_view, update_student_marks_view, student_delete_view


urlpatterns = [
    path('add-student/', add_student_view, name='add-student'),
    path('', show_student_view, name=''),
    path('update-marks/<pk>/', update_student_marks_view, name='update-marks'),
    path('delete-student/<pk>/', student_delete_view, name='delete-student'),
]