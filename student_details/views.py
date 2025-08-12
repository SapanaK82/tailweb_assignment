from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from .forms import StudentDetailsModelForm
from .models import StudentDetails, AuditLog
from teacher_auth.models import TeacherPortal
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .utils import calculate_new_marks 
# Create your views here.


def add_student_view(request):
    if request.method == 'POST': 
        teacher_id = request.session.get('teacher_id')
        print(teacher_id)
        if not teacher_id:
            messages.error(request, 'You must be logged in to add a student.')
            return redirect('teacher-signin')
        
        name = request.POST.get('name')
        subject = request.POST.get('subject')
        marks = int(request.POST.get('marks'))

        teacher = TeacherPortal.objects.get(id=teacher_id)
        try:
            student = StudentDetails.objects.get(name=name, subject=subject, teacher=teacher)
            #print(student.teacher)
            old_marks = student.marks
            new_marks = calculate_new_marks(student.marks, marks)

            if new_marks > 100:
                return HttpResponse('total marks can not exceed 100.')
                
            student.marks = new_marks
            student.save()

            AuditLog.objects.create(
                student=student, updated_by=teacher, new_marks=new_marks, old_marks=old_marks
            )

            messages.success(request, 'Marks updated successfully.')

        except StudentDetails.DoesNotExist:
                
            student = StudentDetails.objects.create(
                name=name, subject=subject, marks=marks, teacher=teacher
            )

            AuditLog.objects.create(
                student=student, updated_by=teacher, old_marks=marks
            )

            messages.success(request, 'Student added successfully to the record and Auditlog table.')
        return redirect('')  


    '''
    print(request.session['teacher_id'])
    teacher = TeacherPortal.objects.get(id=request.session['teacher_id'])
    print(teacher)
    form = StudentDetailsModelForm()
    if request.method == 'POST':
        form = StudentDetailsModelForm(request.POST)
        if form.is_valid():
            
            student = form.save(commit=False)
            student.teacher = TeacherPortal.objects.get(id=request.session['teacher_id'])
            student.save()
            return redirect('')
    template_name = 'student_details/addstudents.html'
    context = {'form':form, 'teacher' : teacher}
    return render(request, template_name, context)
'''


def show_student_view(request):
    teacher = TeacherPortal.objects.get(id=request.session['teacher_id'])
    student = StudentDetails.objects.all()
    template_name = 'student_details/showstudents.html'
    context = {'data' : student, 'teacher':teacher}
    return render(request, template_name, context)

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
                return redirect('')
    else:
        return HttpResponse('Request denied')
    template_name = 'student_details/addstudents.html'
    context = {'form':form}
    return render(request, template_name, context)

def student_delete_view(request, pk):
    obj = StudentDetails.objects.get(id=pk)
    if request.method == 'POST':
        obj.delete()
        return redirect('')
    template_name = 'student_details/deletestudent.html'
    context = {'data' : obj}
    return render(request, template_name, context)
