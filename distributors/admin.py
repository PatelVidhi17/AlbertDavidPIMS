
from django.contrib import admin
from .models import DistributorEnquiry


@admin.register(DistributorEnquiry)
class DistributorEnquiryAdmin(admin.ModelAdmin):

    list_display = (
        'company_name',
        'contact_person',
        'email',
        'phone',
        'city',
        'status',
        'created_at',
    )

    list_filter = ('status', 'state', 'created_at')

    search_fields = (
        'company_name',
        'contact_person',
        'email',
        'phone',
        'city',
    )

    readonly_fields = ('created_at',)

    list_per_page = 20
