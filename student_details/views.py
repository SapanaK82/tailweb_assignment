from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from .forms import StudentDetailsModelForm
from .models import StudentDetails, AuditLog
from teacher_auth.models import TeacherPortal
from django.contrib.auth.decorators import login_required
# Create your views here.

#@login_required(login_url='teacher-signin')
def add_student_view(request):
    #print(request.session['teacher_id'])
    teacher = TeacherPortal.objects.get(id=request.session['teacher_id'])
    if request.method == 'POST':
        form = StudentDetailsModelForm(request.POST)
        if form.is_valid():
            student = form.save(commit=False)
            student.teacher = TeacherPortal.objects.get(id=request.session['teacher_id'])
            student.save()
            return redirect('show-student')
    else:
        form = StudentDetailsModelForm()

    template_name = 'student_details/addstudents.html'
    context = {'form':form, 'teacher' : teacher}
    return render(request, template_name, context)

def show_student_view(request):
    student = StudentDetails.objects.all()
    template_name = 'student_details/showstudents.html'
    context = {'data' : student}
    return render(request, template_name, context)

#@login_required(login_url='teacher-signin')
def update_student_marks_view(request, pk):
    obj = StudentDetails.objects.get(id = pk)
    old_marks = obj.marks
    teacher = TeacherPortal.objects.get(id = request.session['teacher_id'])
    #print(teacher, obj.teacher)
    if teacher == obj.teacher:
        form = StudentDetailsModelForm(instance=obj)
        if request.method == 'POST':
            form = StudentDetailsModelForm(request.POST, instance=obj)
            if form.is_valid():
                new_obj = form.save()
                #add data in auditlog
                
                AuditLog.objects.create(
                    updated_by = teacher,
                    student = obj,
                    old_marks = old_marks,
                    new_marks = new_obj.marks

                )
                
                #print(obj.marks, new_obj.marks)
                return redirect('show-student')
    else:
        return HttpResponse('Request denied')
    template_name = 'student_details/addstudents.html'
    context = {'form':form}
    return render(request, template_name, context)

def student_delete_view(request, pk):
    obj = StudentDetails.objects.get(id=pk)
    if request.method == 'POST':
        obj.delete()
        return redirect('show-student')
    template_name = 'student_details/deletestudent.html'
    context = {'data' : obj}
    return render(request, template_name, context)
