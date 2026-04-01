from django.contrib import admin
from .models import Customer, Vendor, PremiumCustomer, RegularCustomer

@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'phone', 'loyalty_points', 'created_at']

@admin.register(Vendor)
class VendorAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'phone', 'shop_name', 'created_at']

@admin.register(PremiumCustomer)
class PremiumCustomerAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'loyalty_points']

@admin.register(RegularCustomer)
class RegularCustomerAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'loyalty_points']