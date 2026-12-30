
from django.contrib import admin
from .models import Product


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'dosage_form', 'is_active')
    list_filter = ('category', 'is_active')
    search_fields = ('name', 'category')
