
from django.shortcuts import render
from django.core.paginator import Paginator
from .models import Product


def product_list(request):

    products = Product.objects.filter(is_active=True).order_by('-created_at')

    search_query = request.GET.get('search', '')
    selected_category = request.GET.get('category', '')

    # SEARCH FILTER
    if search_query:
        products = products.filter(name__icontains=search_query)

    # CATEGORY FILTER
    if selected_category:
        products = products.filter(category=selected_category)

    # PAGINATION - 6 PRODUCTS PER PAGE
    paginator = Paginator(products, 3)

    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    categories = Product.CATEGORY_CHOICES

    context = {
        'products': page_obj,
        'page_obj': page_obj,
        'categories': categories,
        'search_query': search_query,
        'selected_category': selected_category,
    }

    return render(request, 'products.html', context)
