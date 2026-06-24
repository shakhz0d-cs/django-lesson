from django.contrib import admin
from django.urls import path
from .project import numbers, even, min_number, max_number, sum_numbers


urlpatterns = [
    path('admin/', admin.site.urls),
     path('numbers/', numbers),
    path('even/', even),
    path('max/', max_number),
    path('min/', min_number),
    path('sum/', sum_numbers),
]
