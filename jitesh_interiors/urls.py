from django.contrib import admin
from django.urls import path

from leads import views


urlpatterns = [
    path("admin/", admin.site.urls),
    path("", views.home, name="home"),
    path("api/quotes/", views.create_quote, name="create_quote"),
]
