
from django.db import models


class Product(models.Model):

    CATEGORY_CHOICES = [
        ('Amino Acids Infusion', 'Amino Acids Infusion'),
        ('Anti-leishmaniasis', 'Anti-leishmaniasis'),
        ('Haemostat', 'Haemostat'),
        ('Neurotropic Vitamin', 'Neurotropic Vitamin'),
        ('Other', 'Other'),
    ]

    name = models.CharField(max_length=200)

    category = models.CharField(
        max_length=100,
        choices=CATEGORY_CHOICES
    )

    description = models.TextField()

    dosage_form = models.CharField(max_length=100, blank=True)

    official_url = models.URLField(blank=True)

    # Product Image
    image = models.ImageField(
        upload_to='products/',
        blank=True,
        null=True
    )

    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
