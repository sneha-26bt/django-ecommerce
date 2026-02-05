from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.shortcuts import redirect

urlpatterns = [
    # Redirect home → product list
    path('', lambda r: redirect('store:product_list'), name='home'),

    path('admin/', admin.site.urls),

    # Store URLs at root (NO /store/ prefix)
    path('', include('store.urls', namespace='store')),

    # Accounts URLs
    path('accounts/', include(('accounts.urls', 'accounts'), namespace='accounts')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
