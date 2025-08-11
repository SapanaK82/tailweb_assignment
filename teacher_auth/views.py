from django.shortcuts import render, redirect
from .forms import TeacherPortalSignupForm
from .models import TeacherPortal
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
# Create your views here.

def teacher_signup_view(request):
    if request.method == 'POST':
        form = TeacherPortalSignupForm(request.POST)
        if form.is_valid():
            teacher = form.save(commit=False)
            teacher.set_password(form.cleaned_data['password'])
            teacher.save()
            return redirect('teacher-signin')
    else:
        form = TeacherPortalSignupForm()
    template_name = 'teacher_auth/signup.html'
    context = {'form' : form}
    return render(request, template_name, context)


def teacher_signin_view(request):
    if request.method == 'POST':
        uname = request.POST.get('un')
        passw = request.POST.get('pw')

        try:
            teacher = TeacherPortal.objects.get(username = uname)
        except TeacherPortal.DoesNotExist:
            messages.error(request, 'Invalid Username or Password.')
            return redirect('teacher-signin')
        
        if teacher.check_password(passw):
            request.session['teacher_id'] = teacher.id
            messages.success(request, f'Welcome {teacher.first_name + teacher.last_name}!')
            return redirect('add-student')
        
        else:
            messages.error(request, 'Invalid username or password.')
            return redirect('teacher-signin')

    template_name = 'teacher_auth/signin.html'
   
    return render(request, template_name)

def teacher_logout_view(request):
    request.session.flush()
    messages.success(request, 'you have been loged out successfully')
    return redirect('teacher-signin')