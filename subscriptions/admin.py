from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from django.contrib.auth.models import User
from .models import UserProfile


class UserProfileInline(admin.StackedInline):
    model = UserProfile
    can_delete = False
    verbose_name_plural = "Company Information"


class UserAdmin(BaseUserAdmin):
    inlines = (UserProfileInline,)
    list_display = (
        "username",
        "email",
        "first_name",
        "last_name",
        "get_company_name",
        "is_staff",
    )

    def get_company_name(self, instance):
        if (
            hasattr(instance, "userprofile")
            and instance.userprofile.company_name
        ):
            return instance.userprofile.company_name
        return "-"

    get_company_name.short_description = "Company"


admin.site.unregister(User)
admin.site.register(User, UserAdmin)

