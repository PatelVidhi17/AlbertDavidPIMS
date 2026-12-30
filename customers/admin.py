
from django.contrib import admin
from .models import CustomerEnquiry


@admin.register(CustomerEnquiry)
class CustomerEnquiryAdmin(admin.ModelAdmin):

    list_display = (
        'customer_name',
        'email',
        'phone',
        'product',
        'subject',
        'status',
        'created_at',
    )

    list_filter = (
        'status',
        'created_at',
    )

    search_fields = (
        'customer_name',
        'email',
        'phone',
        'subject',
        'product__name',
    )

    readonly_fields = ('created_at',)

    list_per_page = 20
