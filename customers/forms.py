
from django import forms
from .models import CustomerEnquiry


class CustomerEnquiryForm(forms.ModelForm):

    class Meta:
        model = CustomerEnquiry

        fields = [
            'customer_name',
            'email',
            'phone',
            'product',
            'subject',
            'message',
        ]

        widgets = {
            'customer_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter your full name'
            }),

            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter your email address'
            }),

            'phone': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter your phone number'
            }),

            'product': forms.Select(attrs={
                'class': 'form-control'
            }),

            'subject': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter enquiry subject'
            }),

            'message': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Write your enquiry here',
                'rows': 4
            }),
        }
