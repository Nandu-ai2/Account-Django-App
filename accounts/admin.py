from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser

class CustomUserAdmin(UserAdmin):
    model = CustomUser
    fieldsets = UserAdmin.fieldsets + (
        ('Extra', {'fields': ('user_type','profile_pic','address_line1','city','state','pincode')}),
    )

admin.site.register(CustomUser, CustomUserAdmin)
