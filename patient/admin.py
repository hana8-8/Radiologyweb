from django.contrib import admin
from .models import Patient

@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = ('username', 'email', 'phone', 'age', 'gender')
    search_fields = ('user_username', 'user_email')

    def username(self, obj):
        return obj.user.username

    def email(self, obj):
        return obj.user.email
