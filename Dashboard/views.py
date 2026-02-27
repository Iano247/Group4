
from django.shortcuts import render, redirect, get_object_or_404

from Dashboard.models import Student


# Create your views here.
def dashboard(request):
    students = Student.objects.all()
    return render(request, 'dashboard.html', {'students': students})

def add_student(request):
    if request.method == 'POST':
        image = request.FILES.get('image')
        name = request.POST.get('name')
        gender = request.POST.get('gender')
        course = request.POST.get('course')
        age = request.POST.get('age')
        email = request.POST.get('email')

        Student.objects.create(
            image=image,
            name=name,
            gender=gender,
            course=course,
            age=age,
            email=email)
        return redirect('dashboard')
    return render(request, 'add_student.html')


def update_student(request,id):
    student = get_object_or_404(Student, id=id)
    if request.method == 'POST':
        if request.FILES.get('image'):
            student.image = request.FILES.get('image')
        student.name = request.POST.get('name')
        student.gender = request.POST.get('gender')
        student.course = request.POST.get('course')
        student.age = request.POST.get('age')
        student.email = request.POST.get('email')
        student.save()
        return redirect('dashboard')
    return render(request, 'update_student.html', {'student' : student})


def delete_item(request,pk):
    item = get_object_or_404(Student, pk=pk)
    if request.method == 'POST':
        if 'soft_delete' in request.POST:
            item.is_active = False
        item.save()
    else:
        item.delete()
    return redirect('item_list')
