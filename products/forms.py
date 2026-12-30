
from django import forms
from .models import Product


class ProductForm(forms.ModelForm):

    class Meta:
        model = Product

        fields = [
            'name',
            'category',
            'description',
            'dosage_form',
            'official_url',
            'image',
            'is_active',
        ]

        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter product name'
            }),

            'category': forms.Select(attrs={
                'class': 'form-select'
            }),

            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': 'Enter product description'
            }),

            'dosage_form': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'e.g. Injectable, Tablet, Capsule'
            }),

            'official_url': forms.URLInput(attrs={
                'class': 'form-control',
                'placeholder': 'https://example.com'
            }),

            'image': forms.ClearableFileInput(attrs={
                'class': 'form-control',
                'accept': 'image/*'
            }),

            'is_active': forms.CheckboxInput(attrs={
                'class': 'form-check-input'
            }),
        }

        labels = {
            'name': 'Product Name',
            'category': 'Product Category',
            'description': 'Product Description',
            'dosage_form': 'Dosage Form',
            'official_url': 'Official Website URL',
            'image': 'Product Image',
            'is_active': 'Active Product',
        }
