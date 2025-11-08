from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone

class UserProfile(models.Model):
    USER_TYPES = (
        ('admin', 'Administrator'),
        ('staff', 'Processing Staff'),
    )
    
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    user_type = models.CharField(max_length=10, choices=USER_TYPES)
    phone_number = models.CharField(max_length=15, blank=True)
    department = models.CharField(max_length=100, blank=True)
    
    def __str__(self):
        return f"{self.user.username} - {self.user_type}"

class FoodCategory(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    
    def __str__(self):
        return self.name

class FoodItem(models.Model):
    PROCESSING_STAGES = (
        ('raw', 'Raw'),
        ('cleaned', 'Cleaned'),
        ('processed', 'Processed'),
        ('packed', 'Packed'),
        ('dispatched', 'Dispatched'),
    )
    
    QUALITY_STATUS = (
        ('pending', 'Pending Check'),
        ('passed', 'Passed'),
        ('failed', 'Failed'),
    )
    
    batch_id = models.CharField(max_length=20, unique=True)
    name = models.CharField(max_length=200)
    category = models.ForeignKey(FoodCategory, on_delete=models.CASCADE)
    description = models.TextField(blank=True)
    processing_stage = models.CharField(max_length=20, choices=PROCESSING_STAGES, default='raw')
    quality_status = models.CharField(max_length=20, choices=QUALITY_STATUS, default='pending')
    quantity = models.DecimalField(max_digits=10, decimal_places=2)  # in kg
    production_date = models.DateField(default=timezone.now)
    expiry_date = models.DateField()
    assigned_staff = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, limit_choices_to={'userprofile__user_type': 'staff'})
    created_by = models.ForeignKey(User, on_delete=models.CASCADE, related_name='created_items')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.batch_id} - {self.name}"
    
    def get_stage_progress(self):
        stages = ['raw', 'cleaned', 'processed', 'packed', 'dispatched']
        current_index = stages.index(self.processing_stage)
        return (current_index + 1) * 20  # 20% per stage
    
    class Meta:
        ordering = ['-created_at']

class ProcessingLog(models.Model):
    food_item = models.ForeignKey(FoodItem, on_delete=models.CASCADE)
    previous_stage = models.CharField(max_length=20)
    new_stage = models.CharField(max_length=20)
    changed_by = models.ForeignKey(User, on_delete=models.CASCADE)
    change_date = models.DateTimeField(auto_now_add=True)
    notes = models.TextField(blank=True)
    
    def __str__(self):
        return f"{self.food_item.batch_id} - {self.previous_stage} to {self.new_stage}"

class QualityCheck(models.Model):
    food_item = models.OneToOneField(FoodItem, on_delete=models.CASCADE)
    temperature = models.DecimalField(max_digits=5, decimal_places=2, help_text="Temperature in °C")
    humidity = models.DecimalField(max_digits=5, decimal_places=2, help_text="Humidity in %")
    ph_level = models.DecimalField(max_digits=4, decimal_places=2, null=True, blank=True)
    checked_by = models.ForeignKey(User, on_delete=models.CASCADE)
    check_date = models.DateTimeField(auto_now_add=True)
    prediction_result = models.CharField(max_length=20, choices=FoodItem.QUALITY_STATUS)
    actual_result = models.CharField(max_length=20, choices=FoodItem.QUALITY_STATUS, blank=True)
    notes = models.TextField(blank=True)
    
    def __str__(self):
        return f"Quality Check - {self.food_item.batch_id}"

class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    subject = models.CharField(max_length=200)
    message = models.TextField()
    submitted_at = models.DateTimeField(auto_now_add=True)
    is_resolved = models.BooleanField(default=False)
    
    def __str__(self):
        return f"{self.subject} - {self.name}"