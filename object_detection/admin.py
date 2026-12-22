from django.contrib import admin
from .models import Prediction

# Register your models here.
@admin.register(Prediction)
class PredictionAdmin(admin.ModelAdmin):
    list_display = ("id", "image", "label", "created_at")
    list_filter = ("id", "image", "label", "created_at")
    search_fields = ("image", "label")
    list_select_related = ("image", "label")
