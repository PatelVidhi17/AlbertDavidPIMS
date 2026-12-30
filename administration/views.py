
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib.auth import logout
from django.contrib import messages
from django.db.models import Q
from django.db.models.deletion import ProtectedError
from django.views.decorators.http import require_POST

from products.models import Product
from products.forms import ProductForm
from customers.models import CustomerEnquiry
from distributors.models import DistributorEnquiry


# ==========================================
# ADMIN DASHBOARD
# ==========================================

@staff_member_required
def dashboard(request):

    from django.db.models import Count

    context = {
        'total_products': Product.objects.count(),

        'total_customer_enquiries': CustomerEnquiry.objects.count(),

        'total_distributor_enquiries': DistributorEnquiry.objects.count(),

        'pending_customer_enquiries': CustomerEnquiry.objects.filter(
            status='Pending'
        ).count(),

        'pending_distributor_enquiries': DistributorEnquiry.objects.filter(
            status='Pending'
        ).count(),

        'recent_customer_enquiries': CustomerEnquiry.objects.order_by(
            '-created_at'
        )[:5],

        'recent_distributor_enquiries': DistributorEnquiry.objects.order_by(
            '-created_at'
        )[:5],

        # Latest 5 Products
        'recent_products': Product.objects.order_by(
            '-created_at'
        )[:5],

        'product_categories': Product.objects.values(
            'category'
        ).annotate(
            total=Count('id')
        ).order_by('category'),

        # ENQUIRY STATUS SUMMARY

        'pending_total': (
            CustomerEnquiry.objects.filter(status='Pending').count()
            + DistributorEnquiry.objects.filter(status='Pending').count()
        ),

        'reviewed_total': (
            CustomerEnquiry.objects.filter(status='Reviewed').count()
            + DistributorEnquiry.objects.filter(status='Reviewed').count()
        ),

        'approved_total': DistributorEnquiry.objects.filter(
            status='Approved'
        ).count(),

        'resolved_total': CustomerEnquiry.objects.filter(
            status='Resolved'
        ).count(),

        'rejected_total': (
            CustomerEnquiry.objects.filter(status='Rejected').count()
            + DistributorEnquiry.objects.filter(status='Rejected').count()
        ),
    }

    return render(request, 'admin_dashboard.html', context)


# ==========================================
# ADMIN SEARCH
# ==========================================

@staff_member_required
def admin_search(request):

    query = request.GET.get('q', '').strip()

    products = Product.objects.none()
    customers = CustomerEnquiry.objects.none()
    distributors = DistributorEnquiry.objects.none()

    if query:

        products = Product.objects.filter(
            Q(name__icontains=query) |
            Q(category__icontains=query)
        )

        customers = CustomerEnquiry.objects.filter(
            Q(customer_name__icontains=query) |
            Q(email__icontains=query)
        )

        distributors = DistributorEnquiry.objects.filter(
            Q(company_name__icontains=query) |
            Q(contact_person__icontains=query)
        )

    context = {
        'query': query,
        'products': products,
        'customers': customers,
        'distributors': distributors,
    }

    return render(request, 'admin_search_results.html', context)


# ==========================================
# ADMIN LOGOUT
# ==========================================

@require_POST
@staff_member_required
def admin_logout(request):

    logout(request)

    return redirect('home')


# ==========================================
# PRODUCT MANAGEMENT
# ==========================================

@staff_member_required
def manage_products(request):

    products = Product.objects.all().order_by('-created_at')

    context = {
        'products': products,
        'total_products': products.count(),
        'active_products': products.filter(is_active=True).count(),
        'inactive_products': products.filter(is_active=False).count(),
    }

    return render(request, 'admin_manage_products.html', context)


@staff_member_required
def add_product(request):

    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES)

        if form.is_valid():
            form.save()
            messages.success(request, 'Product added successfully!')
            return redirect('manage_products')

    else:
        form = ProductForm()

    return render(request, 'admin_add_product.html', {
        'form': form
    })

@staff_member_required
def edit_product(request, product_id):

    product = get_object_or_404(Product, id=product_id)

    if request.method == 'POST':

        form = ProductForm(
            request.POST,
            request.FILES,
            instance=product
        )

        if form.is_valid():

            form.save()

            messages.success(
                request,
                'Product updated successfully!'
            )

            return redirect('manage_products')

    else:

        form = ProductForm(instance=product)

    return render(request, 'admin_edit_product.html', {
        'form': form,
        'product': product
    })

@require_POST
@staff_member_required
def delete_product(request, product_id):

    product = get_object_or_404(Product, id=product_id)

    try:

        product.delete()

        messages.success(request, 'Product deleted successfully!')

    except ProtectedError:

        messages.error(
            request,
            'This product cannot be deleted because customer enquiries are linked to it.'
        )

    return redirect('manage_products')


# ==========================================
# CUSTOMER ENQUIRY MANAGEMENT
# ==========================================

@staff_member_required
def manage_customer_enquiries(request):

    enquiries = CustomerEnquiry.objects.select_related(
        'product'
    ).order_by('-created_at')

    context = {
        'enquiries': enquiries,
        'total_enquiries': enquiries.count(),

        'pending_enquiries': enquiries.filter(
            status='Pending'
        ).count(),

        'reviewed_enquiries': enquiries.filter(
            status='Reviewed'
        ).count(),

        'resolved_enquiries': enquiries.filter(
            status='Resolved'
        ).count(),
    }

    return render(
        request,
        'admin_manage_customer_enquiries.html',
        context
    )


@require_POST
@staff_member_required
def update_customer_enquiry_status(request, enquiry_id):

    enquiry = get_object_or_404(
        CustomerEnquiry,
        id=enquiry_id
    )

    new_status = request.POST.get('status')

    allowed_statuses = [
        'Pending',
        'Reviewed',
        'Resolved',
        'Rejected',
    ]

    if new_status in allowed_statuses:

        enquiry.status = new_status

        enquiry.save(update_fields=['status'])

        messages.success(
            request,
            'Customer enquiry status updated successfully!'
        )

    else:

        messages.error(request, 'Invalid enquiry status.')

    return redirect('manage_customer_enquiries')


@require_POST
@staff_member_required
def delete_customer_enquiry(request, enquiry_id):

    enquiry = get_object_or_404(
        CustomerEnquiry,
        id=enquiry_id
    )

    enquiry.delete()

    messages.success(
        request,
        'Customer enquiry deleted successfully!'
    )

    return redirect('manage_customer_enquiries')


# ==========================================
# DISTRIBUTOR ENQUIRY MANAGEMENT
# ==========================================

@staff_member_required
def manage_distributor_enquiries(request):

    enquiries = DistributorEnquiry.objects.all().order_by('-created_at')

    context = {
        'enquiries': enquiries,
        'total_enquiries': enquiries.count(),

        'pending_enquiries': enquiries.filter(
            status='Pending'
        ).count(),

        'reviewed_enquiries': enquiries.filter(
            status='Reviewed'
        ).count(),

        'approved_enquiries': enquiries.filter(
            status='Approved'
        ).count(),

        'rejected_enquiries': enquiries.filter(
            status='Rejected'
        ).count(),
    }

    return render(
        request,
        'admin_manage_distributor_enquiries.html',
        context
    )


@require_POST
@staff_member_required
def update_distributor_enquiry_status(request, enquiry_id):

    enquiry = get_object_or_404(
        DistributorEnquiry,
        id=enquiry_id
    )

    new_status = request.POST.get('status')

    allowed_statuses = [
        'Pending',
        'Reviewed',
        'Approved',
        'Rejected'
    ]

    if new_status in allowed_statuses:

        enquiry.status = new_status

        enquiry.save(update_fields=['status'])

        messages.success(
            request,
            'Distributor enquiry status updated successfully!'
        )

    else:

        messages.error(request, 'Invalid enquiry status.')

    return redirect('manage_distributor_enquiries')


@require_POST
@staff_member_required
def delete_distributor_enquiry(request, enquiry_id):

    enquiry = get_object_or_404(
        DistributorEnquiry,
        id=enquiry_id
    )

    enquiry.delete()

    messages.success(
        request,
        'Distributor enquiry deleted successfully!'
    )

    return redirect('manage_distributor_enquiries')
