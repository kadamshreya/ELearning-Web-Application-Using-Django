from django.shortcuts import render, redirect, get_object_or_404
from .models import Course, Enrollment
from .forms import ContactForm


def home(request):
    return render(request, "enrollments/home.html")
 
def course_list(request):
    courses = Course.objects.all()
    return render(request, "enrollments/course_list.html", {"courses": courses})

def about(request):
    return render(request, 'enrollments/about.html')


def contact(request):
    success = False

    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()  # or handle the data (send email, store in DB, etc.)
            success = True
            form = ContactForm()  # reset the form after success
    else:
        form = ContactForm()

    return render(request, "enrollments/contact.html", {"form": form, "success": success})


def enroll_course(request, course_id):
    course = get_object_or_404(Course, id=course_id)
    success_course_title = None

    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        phone = request.POST.get("phone")
        message = request.POST.get("message")

        # Save enrollment
        Enrollment.objects.create(
            course=course,
            name=name,
            email=email,
            phone=phone,
            message=message
        )

        # Pass course title to show toast
        success_course_title = course.title

    courses = Course.objects.all()
    return render(request, "enrollments/course_list.html", {
        "courses": courses,
        "success_course_title": success_course_title
    })