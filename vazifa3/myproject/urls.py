from django.contrib import admin
from django.urls import path
from .project import upper, lower, length, reverse, concat

urlpatterns = [
    path('admin/', admin.site.urls),
    path('upper/', upper),
    path('lower/', lower),
    path('length/', length),
    path('reverse/', reverse),
    path('concat/', concat)
]
