from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages
from django.db.models import Count, Q
from django.http import JsonResponse
from .models import *
from .forms import *
import random
from datetime import date, timedelta



from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import CustomUserCreationForm

def register(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Account created successfully! Please log in.')
            return redirect('login')
    else:
        form = CustomUserCreationForm()
    return render(request, 'food_app/register.html', {'form': form})

def staff_required(function=None):
    actual_decorator = user_passes_test(
        lambda u: u.is_authenticated and hasattr(u, 'userprofile') and u.userprofile.user_type in ['admin', 'staff']
    )
    if function:
        return actual_decorator(function)
    return actual_decorator

def admin_required(function=None):
    actual_decorator = user_passes_test(
        lambda u: u.is_authenticated and hasattr(u, 'userprofile') and u.userprofile.user_type == 'admin'
    )
    if function:
        return actual_decorator(function)
    return actual_decorator

def home(request):
    return render(request, 'food_app/home.html')

@login_required
def dashboard(request):
    # Get statistics for dashboard
    total_items = FoodItem.objects.count()
    items_by_stage = FoodItem.objects.values('processing_stage').annotate(count=Count('id'))
    items_by_quality = FoodItem.objects.values('quality_status').annotate(count=Count('id'))
    
    # Today's statistics
    today = date.today()
    today_items = FoodItem.objects.filter(production_date=today).count()
    
    # Items assigned to current staff user
    if hasattr(request.user, 'userprofile') and request.user.userprofile.user_type == 'staff':
        assigned_items = FoodItem.objects.filter(assigned_staff=request.user).count()
        pending_tasks = FoodItem.objects.filter(
            assigned_staff=request.user,
            processing_stage__in=['raw', 'cleaned', 'processed']
        ).count()
    else:
        assigned_items = 0
        pending_tasks = 0
    
    context = {
        'total_items': total_items,
        'items_by_stage': list(items_by_stage),
        'items_by_quality': list(items_by_quality),
        'today_items': today_items,
        'assigned_items': assigned_items,
        'pending_tasks': pending_tasks,
    }
    return render(request, 'food_app/dashboard.html', context)

@login_required
@staff_required
def food_item_list(request):
    items = FoodItem.objects.all()
    
    # Filtering
    stage_filter = request.GET.get('stage')
    quality_filter = request.GET.get('quality')
    
    if stage_filter:
        items = items.filter(processing_stage=stage_filter)
    if quality_filter:
        items = items.filter(quality_status=quality_filter)
    
    context = {
        'items': items,
        'stage_filter': stage_filter,
        'quality_filter': quality_filter,
    }
    return render(request, 'food_app/food_item_list.html', context)

@login_required
@admin_required
def food_item_create(request):
    if request.method == 'POST':
        form = FoodItemForm(request.POST)
        if form.is_valid():
            food_item = form.save(commit=False)
            food_item.created_by = request.user
            food_item.save()
            messages.success(request, 'Food item created successfully!')
            return redirect('food_item_list')
    else:
        form = FoodItemForm()
    
    return render(request, 'food_app/food_item_form.html', {'form': form, 'title': 'Add Food Item'})

@login_required
@staff_required
def food_item_update(request, pk):
    food_item = get_object_or_404(FoodItem, pk=pk)
    
    if request.method == 'POST':
        previous_stage = food_item.processing_stage
        form = FoodItemForm(request.POST, instance=food_item)
        if form.is_valid():
            updated_item = form.save()
            
            # Log stage change if it occurred
            if previous_stage != updated_item.processing_stage:
                ProcessingLog.objects.create(
                    food_item=updated_item,
                    previous_stage=previous_stage,
                    new_stage=updated_item.processing_stage,
                    changed_by=request.user
                )
            
            messages.success(request, 'Food item updated successfully!')
            return redirect('food_item_list')
    else:
        form = FoodItemForm(instance=food_item)
    
    return render(request, 'food_app/food_item_form.html', {'form': form, 'title': 'Update Food Item'})

@login_required
@admin_required
def food_item_delete(request, pk):
    food_item = get_object_or_404(FoodItem, pk=pk)
    if request.method == 'POST':
        food_item.delete()
        messages.success(request, 'Food item deleted successfully!')
        return redirect('food_item_list')
    
    return render(request, 'food_app/food_item_confirm_delete.html', {'item': food_item})

@login_required
@staff_required
def update_processing_stage(request, pk):
    food_item = get_object_or_404(FoodItem, pk=pk)
    
    if request.method == 'POST':
        previous_stage = food_item.processing_stage
        new_stage = request.POST.get('processing_stage')
        
        if new_stage in dict(FoodItem.PROCESSING_STAGES):
            food_item.processing_stage = new_stage
            food_item.save()
            
            # Log the stage change
            ProcessingLog.objects.create(
                food_item=food_item,
                previous_stage=previous_stage,
                new_stage=new_stage,
                changed_by=request.user
            )
            
            messages.success(request, f'Processing stage updated to {new_stage}!')
        else:
            messages.error(request, 'Invalid processing stage!')
    
    return redirect('food_item_list')

# @login_required
# @staff_required
# def quality_prediction(request, pk):
#     food_item = get_object_or_404(FoodItem, pk=pk)
    
#     if request.method == 'POST':
#         form = QualityCheckForm(request.POST)
#         if form.is_valid():
#             quality_check = form.save(commit=False)
#             quality_check.food_item = food_item
#             quality_check.checked_by = request.user
            
#             # AI-based Quality Prediction (Dummy Logic)
#             temperature = quality_check.temperature
#             humidity = quality_check.humidity
            
#             # Simple prediction logic (can be enhanced)
#             if 2 <= temperature <= 8 and 30 <= humidity <= 60:
#                 prediction = 'passed'
#             else:
#                 prediction = 'failed'
            
#             quality_check.prediction_result = prediction
#             quality_check.save()
            
#             # Update food item quality status
#             food_item.quality_status = prediction
#             food_item.save()
            
#             messages.success(request, f'Quality prediction completed: {prediction.upper()}')
#             return redirect('food_item_list')
#     else:
#         form = QualityCheckForm()
    
#     context = {
#         'form': form,
#         'food_item': food_item,
#     }
#     return render(request, 'food_app/quality_prediction.html', context)

@login_required
@staff_required
def quality_prediction(request, pk):
    food_item = get_object_or_404(FoodItem, pk=pk)
    
    # Check if quality check already exists for this food item
    try:
        quality_check = QualityCheck.objects.get(food_item=food_item)
        # If exists, we'll update it
        is_update = True
    except QualityCheck.DoesNotExist:
        # If doesn't exist, create new
        quality_check = QualityCheck(food_item=food_item)
        is_update = False
    
    if request.method == 'POST':
        form = QualityCheckForm(request.POST, instance=quality_check)
        if form.is_valid():
            quality_check = form.save(commit=False)
            quality_check.food_item = food_item
            quality_check.checked_by = request.user
            
            # AI-based Quality Prediction (Dummy Logic)
            temperature = quality_check.temperature
            humidity = quality_check.humidity
            
            # Simple prediction logic (can be enhanced)
            if 2 <= temperature <= 8 and 30 <= humidity <= 60:
                prediction = 'passed'
            else:
                prediction = 'failed'
            
            quality_check.prediction_result = prediction
            quality_check.save()
            
            # Update food item quality status
            food_item.quality_status = prediction
            food_item.save()
            
            if is_update:
                messages.success(request, f'Quality prediction updated: {prediction.upper()}')
            else:
                messages.success(request, f'Quality prediction completed: {prediction.upper()}')
            
            return redirect('food_item_list')
    else:
        form = QualityCheckForm(instance=quality_check)
    
    context = {
        'form': form,
        'food_item': food_item,
        'is_update': is_update,
    }
    return render(request, 'food_app/quality_prediction.html', context)

@login_required
def my_tasks(request):
    if hasattr(request.user, 'userprofile') and request.user.userprofile.user_type == 'staff':
        tasks = FoodItem.objects.filter(assigned_staff=request.user)
        context = {'tasks': tasks}
    else:
        context = {'tasks': []}
        messages.info(request, 'This page is for staff members only.')
    
    return render(request, 'food_app/my_tasks.html', context)

def about_us(request):
    return render(request, 'food_app/about_us.html')

def contact_us(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Thank you for your message! We will get back to you soon.')
            return redirect('contact_us')
    else:
        form = ContactForm()
    
    return render(request, 'food_app/contact_us.html', {'form': form})

def help_page(request):
    return render(request, 'food_app/help.html')

# API endpoints for charts
@login_required
def dashboard_data(request):
    # Data for charts
    stages_data = FoodItem.objects.values('processing_stage').annotate(count=Count('id'))
    quality_data = FoodItem.objects.values('quality_status').annotate(count=Count('id'))
    
    # Weekly production data
    today = date.today()
    week_ago = today - timedelta(days=7)
    daily_data = []
    
    for i in range(7):
        day = week_ago + timedelta(days=i)
        count = FoodItem.objects.filter(production_date=day).count()
        daily_data.append({
            'date': day.strftime('%Y-%m-%d'),
            'count': count
        })
    
    return JsonResponse({
        'stages_data': list(stages_data),
        'quality_data': list(quality_data),
        'daily_data': daily_data
    })