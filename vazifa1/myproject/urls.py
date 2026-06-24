from django.contrib import admin
from django.urls import path
from .project import home, about, services, contact, team

urlpatterns = [
    path('admin/', admin.site.urls),
    path("home", home),
    path("about", about),
    path("contact", contact),
    path("services", services),
    path("team", team)
]
