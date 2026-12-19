
from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Q
from .models import Student, SchoolClass, ClassArm


def home(request):
    total_students = Student.objects.count()

    recent_students = Student.objects.order_by(
        '-date_registered'
    )[:5]

    return render(request, 'core/index.html', {
        'total_students': total_students,
        'recent_students': recent_students,
    })


def students(request):
    all_students = Student.objects.all().order_by('-date_registered')

    search_query = request.GET.get('search', '').strip()
    class_filter = request.GET.get('class_name', '').strip()

    if search_query:
        all_students = all_students.filter(
            Q(admission_number__icontains=search_query)
            | Q(first_name__icontains=search_query)
            | Q(last_name__icontains=search_query)
        )

    if class_filter:
        all_students = all_students.filter(
            class_name__iexact=class_filter
        )

    classes = Student.objects.order_by(
        'class_name'
    ).values_list('class_name', flat=True).distinct()

    return render(request, 'core/students.html', {
        'students': all_students,
        'search_query': search_query,
        'class_filter': class_filter,
        'classes': classes,
    })


def student_profile(request, student_id):
    student = get_object_or_404(Student, id=student_id)

    return render(request, 'core/student_profile.html', {
        'student': student
    })


def add_student(request):
    if request.method == 'POST':
        Student.objects.create(
            admission_number=request.POST.get('admission_number'),
            first_name=request.POST.get('first_name'),
            last_name=request.POST.get('last_name'),
            gender=request.POST.get('gender'),
            date_of_birth=request.POST.get('date_of_birth'),
            class_name=request.POST.get('class_name'),
            guardian_name=request.POST.get('guardian_name'),
            guardian_phone=request.POST.get('guardian_phone'),
            address=request.POST.get('address'),
        )

        return redirect('students')

    return render(request, 'core/add_student.html')


def edit_student(request, student_id):
    student = get_object_or_404(Student, id=student_id)

    if request.method == 'POST':
        student.admission_number = request.POST.get('admission_number')
        student.first_name = request.POST.get('first_name')
        student.last_name = request.POST.get('last_name')
        student.gender = request.POST.get('gender')
        student.date_of_birth = request.POST.get('date_of_birth')
        student.class_name = request.POST.get('class_name')
        student.guardian_name = request.POST.get('guardian_name')
        student.guardian_phone = request.POST.get('guardian_phone')
        student.address = request.POST.get('address')

        student.save()

        return redirect('student_profile', student_id=student.id)

    return render(request, 'core/edit_student.html', {
        'student': student
    })


def delete_student(request, student_id):
    student = get_object_or_404(Student, id=student_id)

    if request.method == 'POST':
        student.delete()
        return redirect('students')

    return render(request, 'core/delete_student.html', {
        'student': student
    })


def classes(request):
    all_classes = SchoolClass.objects.all().order_by('name')

    return render(request, 'core/classes.html', {
        'classes': all_classes
    })


def add_class(request):
    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        description = request.POST.get('description', '').strip()

        if name:
            SchoolClass.objects.create(
                name=name,
                description=description
            )
            return redirect('classes')

    return render(request, 'core/add_class.html')


def edit_class(request, class_id):
    school_class = get_object_or_404(SchoolClass, id=class_id)

    if request.method == 'POST':
        school_class.name = request.POST.get('name')
        school_class.description = request.POST.get('description')

        school_class.save()

        return redirect('classes')

    return render(request, 'core/edit_class.html', {
        'school_class': school_class
    })


def delete_class(request, class_id):
    school_class = get_object_or_404(SchoolClass, id=class_id)

    if request.method == 'POST':
        school_class.delete()
        return redirect('classes')

    return render(request, 'core/delete_class.html', {
        'school_class': school_class
    })


def class_arms(request):
    all_classes = SchoolClass.objects.prefetch_related(
        'arms'
    ).order_by('name')

    return render(request, 'core/class_arms.html', {
        'classes': all_classes
    })


def add_arm(request):
    if request.method == 'POST':
        school_class_id = request.POST.get('school_class')
        name = request.POST.get('name', '').strip()

        school_class = get_object_or_404(
            SchoolClass,
            id=school_class_id
        )

        if name:
            ClassArm.objects.create(
                school_class=school_class,
                name=name
            )

            return redirect('class_arms')

    all_classes = SchoolClass.objects.all().order_by('name')

    return render(request, 'core/add_arm.html', {
        'classes': all_classes
    })


def edit_arm(request, arm_id):
    arm = get_object_or_404(ClassArm, id=arm_id)

    if request.method == 'POST':
        arm.name = request.POST.get('name', '').strip()

        if arm.name:
            arm.save()
            return redirect('class_arms')

    return render(request, 'core/edit_arm.html', {
        'arm': arm
    })


def delete_arm(request, arm_id):
    arm = get_object_or_404(ClassArm, id=arm_id)

    if request.method == 'POST':
        arm.delete()
        return redirect('class_arms')

    return render(request, 'core/delete_arm.html', {
        'arm': arm
    })
