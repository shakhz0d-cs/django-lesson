from django.contrib import admin
from django.urls import path
from .project import student1, student2, student3, best_student, result


urlpatterns = [
    path('admin/', admin.site.urls),
    path('student1/', student1),
    path('student2/', student2),
    path('student3/', student3),
    path('best/', best_student),
    path('result/', result),
]
