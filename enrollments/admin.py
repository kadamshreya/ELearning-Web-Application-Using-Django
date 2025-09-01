from django.contrib import admin
from .models import Contact, Course, Enrollment

admin.site.register(Course)
admin.site.register(Enrollment)
admin.site.register(Contact)