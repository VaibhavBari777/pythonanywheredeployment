from django.contrib import admin
from .models import SimpleHotel, AdvancedHotel

# ❌ Default Admin (NO override)
admin.site.register(SimpleHotel)


# ✅ Custom Admin (WITH override)
class AdvancedHotelAdmin(admin.ModelAdmin):
    list_display = ['name', 'location', 'price', 'available_rooms']
    list_filter = ['location']
    search_fields = ['name']
    # readonly_fields = ['price']

admin.site.register(AdvancedHotel, AdvancedHotelAdmin)