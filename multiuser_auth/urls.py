from django.contrib import admin
from django.urls import path, include
from accounts import views

urlpatterns = [
    path('admin/', admin.site.urls),

    # ✅ This line loads all routes from accounts/urls.py
    path('accounts/', include('accounts.urls')),

    # ✅ Optional: make homepage accessible at root URL
    path('', views.homepage, name='homepage'),
]
