from django.urls import path
from django.conf.urls.static import static
from course_enroll import settings
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("course_list/", views.course_list, name="course_list"),
    path("about/", views.about, name="about"),
    path("enroll/<int:course_id>/", views.enroll_course, name="enroll_course"),
    path("contact/", views.contact, name="contact"),
    
]
