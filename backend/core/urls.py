from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path('admin/', admin.site.urls),

    # Authentication & JWT endpoints
    path('api/auth/', include('apps.authentication.urls')),
]
