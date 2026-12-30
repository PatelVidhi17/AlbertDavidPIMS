
from django.db import models
from products.models import Product


class CustomerEnquiry(models.Model):

    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Reviewed', 'Reviewed'),
        ('Resolved', 'Resolved'),
        ('Rejected', 'Rejected'),
    ]

    customer_name = models.CharField(max_length=150)
    email = models.EmailField()
    phone = models.CharField(max_length=15)

    product = models.ForeignKey(
        Product,
        on_delete=models.PROTECT,
        related_name='customer_enquiries'
    )

    subject = models.CharField(max_length=200)
    message = models.TextField()

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='Pending'
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.customer_name + " - " + self.subject
