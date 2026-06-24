from django.contrib import admin
from django.urls import path
from .project import add, subtract, divide, power, multiply

urlpatterns = [
    path('admin/', admin.site.urls),
    path("add", add),
    path('multiply/', multiply),
    path('subtract', subtract),
    path('divide', divide),
    path('power', power)
]
