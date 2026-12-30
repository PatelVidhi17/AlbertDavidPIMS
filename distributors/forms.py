
from django import forms
from .models import DistributorEnquiry


class DistributorEnquiryForm(forms.ModelForm):

    class Meta:
        model = DistributorEnquiry

        fields = [
            'company_name',
            'contact_person',
            'email',
            'phone',
            'business_address',
            'city',
            'state',
            'message',
        ]

        widgets = {
            'company_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter company name'
            }),

            'contact_person': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter contact person name'
            }),

            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter email address'
            }),

            'phone': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter phone number'
            }),

            'business_address': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Enter business address',
                'rows': 3
            }),

            'city': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter city'
            }),

            'state': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter state'
            }),

            'message': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Write your business enquiry',
                'rows': 4
            }),
        }
