
from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='admin_dashboard'),
    path('search/', views.admin_search, name='admin_search'),
    path('products/', views.manage_products, name='manage_products'),
    path('products/add/', views.add_product, name='add_product'),
    path('products/edit/<int:product_id>/', views.edit_product, name='edit_product'),
    path('logout/', views.admin_logout, name='admin_logout'),
    path('products/delete/<int:product_id>/', views.delete_product, name='delete_product' ),
    path('customers/', views.manage_customer_enquiries, name='manage_customer_enquiries' ),
    path('customers/update-status/<int:enquiry_id>/',views.update_customer_enquiry_status,name='update_customer_enquiry_status'),
    path('customers/delete/<int:enquiry_id>/',views.delete_customer_enquiry,name='delete_customer_enquiry'),
    path('distributors/',views.manage_distributor_enquiries,name='manage_distributor_enquiries'),
    path('distributors/update-status/<int:enquiry_id>/',views.update_distributor_enquiry_status,name='update_distributor_enquiry_status'),
    path('distributors/delete/<int:enquiry_id>/',views.delete_distributor_enquiry,name='delete_distributor_enquiry'),
]
