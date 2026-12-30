
from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import DistributorEnquiryForm


def distributor_list(request):
    return render(request, 'distributors.html')


def distributor_enquiry(request):

    if request.method == 'POST':
        form = DistributorEnquiryForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(
                request,
                'Your distributor enquiry has been submitted successfully!'
            )
            return redirect('distributors')

    else:
        form = DistributorEnquiryForm()

    return render(request, 'distributor_enquiry.html', {
        'form': form
    })
