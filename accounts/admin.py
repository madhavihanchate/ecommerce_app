from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from django.contrib.auth.models import User
from .models import Profile


class ProfileInline(admin.StackedInline):
    model = Profile
    can_delete = False


class CustomUserAdmin(UserAdmin):
    inlines = (ProfileInline,)
    list_display = ('username', 'email', 'get_role', 'is_staff', 'date_joined')
    list_filter = ('profile__role', 'is_staff', 'is_superuser')

    def get_role(self, obj):
        return obj.profile.role if hasattr(obj, 'profile') else 'user'
    get_role.short_description = 'Role'
    get_role.admin_order_field = 'profile__role'


admin.site.unregister(User)
admin.site.register(User, CustomUserAdmin)
