from django.urls import path
from .views import teacher_signup_view, teacher_signin_view, teacher_logout_view


urlpatterns = [
    path('teacher-signup/', teacher_signup_view, name='teacher-signup'),
    path('teacher-signin/', teacher_signin_view, name='teacher-signin'),
    path('taecher-logout/', teacher_logout_view, name='teacher-logout')
]