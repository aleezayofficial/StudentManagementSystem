from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Student

def student_list(request):
    students = Student.objects.all().order_by('-id')
    return render(request, 'students/student_list.html', {'students': students})

def add_student(request):
    if request.method == 'POST':
        # Simple form handling for now
        name = request.POST.get('name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        course = request.POST.get('course')
        reg_date = request.POST.get('reg_date')
        
        if name and email:
            Student.objects.create(
                name=name,
                email=email,
                phone=phone,
                course=course,
                reg_date=reg_date
            )
            messages.success(request, 'Student added successfully!')
            return redirect('student_list')
    
    return render(request, 'students/add_student.html')

def edit_student(request, pk):
    student = get_object_or_404(Student, pk=pk)
    if request.method == 'POST':
        student.name = request.POST.get('name', student.name)
        student.email = request.POST.get('email', student.email)
        student.phone = request.POST.get('phone', student.phone)
        student.course = request.POST.get('course', student.course)
        student.reg_date = request.POST.get('reg_date', student.reg_date)
        student.save()
        messages.success(request, 'Student updated successfully!')
        return redirect('student_list')
    
    return render(request, 'students/edit_student.html', {'student': student})

def delete_student(request, pk):
    student = get_object_or_404(Student, pk=pk)
    if request.method == 'POST':
        student.delete()
        messages.success(request, 'Student deleted successfully!')
        return redirect('student_list')
    return render(request, 'students/delete_student.html', {'student': student}) 