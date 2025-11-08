from django.contrib import admin
from .models import *

@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ['user', 'user_type', 'phone_number', 'department']
    list_filter = ['user_type', 'department']
    search_fields = ['user__username', 'user__email', 'phone_number']

@admin.register(FoodCategory)
class FoodCategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'description']
    search_fields = ['name']

class ProcessingLogInline(admin.TabularInline):
    model = ProcessingLog
    extra = 0
    readonly_fields = ['previous_stage', 'new_stage', 'changed_by', 'change_date']

@admin.register(FoodItem)
class FoodItemAdmin(admin.ModelAdmin):
    list_display = ['batch_id', 'name', 'category', 'processing_stage', 'quality_status', 'production_date', 'assigned_staff']
    list_filter = ['category', 'processing_stage', 'quality_status', 'production_date']
    search_fields = ['batch_id', 'name', 'description']
    readonly_fields = ['created_at', 'updated_at']
    inlines = [ProcessingLogInline]

@admin.register(ProcessingLog)
class ProcessingLogAdmin(admin.ModelAdmin):
    list_display = ['food_item', 'previous_stage', 'new_stage', 'changed_by', 'change_date']
    list_filter = ['new_stage', 'change_date']
    readonly_fields = ['food_item', 'previous_stage', 'new_stage', 'changed_by', 'change_date']

@admin.register(QualityCheck)
class QualityCheckAdmin(admin.ModelAdmin):
    list_display = ['food_item', 'temperature', 'humidity', 'prediction_result', 'actual_result', 'checked_by', 'check_date']
    list_filter = ['prediction_result', 'actual_result', 'check_date']
    readonly_fields = ['check_date']

@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'subject', 'submitted_at', 'is_resolved']
    list_filter = ['is_resolved', 'submitted_at']
    readonly_fields = ['name', 'email', 'subject', 'message', 'submitted_at']