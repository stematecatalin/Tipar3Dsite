from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User


@admin.register(User)
class CustomUserAdmin(UserAdmin):
    model = User

    # ce vezi în lista de users
    list_display = ('email', 'first_name', 'last_name', 'is_staff')
    ordering = ('email',)

    # cum arată când editezi un user
    fieldsets = (
        (None, {'fields': ('email', 'password')}),

        ('Informatii personale', {
            'fields': ('first_name', 'last_name')
        }),

        ('Permisiuni', {
            'fields': ('is_active', 'is_staff', 'is_superuser', 'groups', 'user_permissions')
        }),

        ('Date importante', {
            'fields': ('last_login', 'date_joined')
        }),
    )

    # cum arată când creezi user din admin
    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('email', 'first_name', 'last_name', 'password1', 'password2'),
        }),
    )

    search_fields = ('email', 'first_name', 'last_name')