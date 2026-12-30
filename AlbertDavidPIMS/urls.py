from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),

    # Core pages
    path('', include('core.urls')),

    # Main applications
    path('products/', include('products.urls')),
    path('services/', include('services.urls')),
    path('distributors/', include('distributors.urls')),
    path('customers/', include('customers.urls')),

    # Administration
    path('dashboard/', include('administration.urls')),
]

if settings.DEBUG:
    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT
    )