from .views import upload_view, result_view
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path("", upload_view, name="upload"),
    path("result/<int:pk>/", result_view, name="result"),
]
