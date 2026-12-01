from django.contrib import admin
from .models import User, Address
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin


# Register your models here.

class AddressInline(admin.TabularInline):
    model = Address
    extra = 0
    fields = ['recipient_name', 'state', 'line_1', 'line_2', 'phone', 'is_default']

@admin.register(User)
class UserAdmin(BaseUserAdmin):
    list_display = ['username', 'email', 'first_name', 'last_name', 'phone', 'is_active']
    search_fields = ['username', 'email']
    fieldsets = BaseUserAdmin.fieldsets + (("Contact", {'fields': ('phone',)}),)
    inlines = [AddressInline]

@admin.register(Address)
class AddressAdmin(admin.ModelAdmin):
    list_display = ['recipient_name', 'state', 'line_1', 'line_2', 'phone', 'is_default']
    list_filter = ['state', 'is_default']
    search_fields = ['recipient_name', 'state', 'phone']
    randomly_field = ['user']
