
from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import CustomerEnquiryForm


def customer_enquiry(request):

    if request.method == 'POST':
        form = CustomerEnquiryForm(request.POST)

        if form.is_valid():
            form.save()

            messages.success(
                request,
                'Your enquiry has been submitted successfully!'
            )

            return redirect('customer_enquiry')

    else:
        form = CustomerEnquiryForm()

    return render(request, 'customer_enquiry.html', {
        'form': form
    })
