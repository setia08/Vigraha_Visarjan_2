from django.contrib import admin
from django.utils.html import format_html
from .models import CustomUser, NGOResponse, UserSubmission

class CustomUserAdmin(admin.ModelAdmin):
    list_display = ('username', 'email', 'is_ngo', 'ngo_id_display')

    def ngo_id_display(self, obj):
        if obj.is_ngo and obj.ngo_id:
            return format_html('<img src="{}" width="100" height="100"/>', obj.ngo_id.url)
        return "No NGO ID"
    
    ngo_id_display.short_description = "NGO ID"

# Register the model with the admin panel
admin.site.register(CustomUser, CustomUserAdmin)
admin.site.register(UserSubmission)
admin.site.register(NGOResponse)

