from django.contrib import admin
from .models import CustomUser, UserProfile, GarbageCollectorProfile

class UserProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'address', 'area')
    search_fields = ('user__email', 'user__first_name', 'user__last_name', 'address')
    list_filter = ('area',)

class GarbageCollectorProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'salary', 'area')
    search_fields = ('user__email', 'user__first_name', 'user__last_name', 'salary')
    list_filter = ('area',)

class CustomUserAdmin(admin.ModelAdmin):
    list_display = ('email', 'first_name', 'last_name', 'role', 'is_active', 'is_staff')
    search_fields = ('email', 'first_name', 'last_name', 'phone_number')
    list_filter = ('role', 'is_active', 'is_staff', 'gender')
    ordering = ('-created_at',)

admin.site.register(CustomUser, CustomUserAdmin)
admin.site.register(GarbageCollectorProfile, GarbageCollectorProfileAdmin)
admin.site.register(UserProfile, UserProfileAdmin)