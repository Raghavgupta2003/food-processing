from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    # Authentication
    path('login/', auth_views.LoginView.as_view(template_name='food_app/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('register/', views.register, name='register'),
    
    # Core Pages
    path('', views.home, name='home'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('about/', views.about_us, name='about_us'),
    path('contact/', views.contact_us, name='contact_us'),
    path('help/', views.help_page, name='help'),
    
    # Food Items
    path('food-items/', views.food_item_list, name='food_item_list'),
    path('food-items/create/', views.food_item_create, name='food_item_create'),
    path('food-items/<int:pk>/update/', views.food_item_update, name='food_item_update'),
    path('food-items/<int:pk>/delete/', views.food_item_delete, name='food_item_delete'),
    path('food-items/<int:pk>/update-stage/', views.update_processing_stage, name='update_processing_stage'),
    path('food-items/<int:pk>/quality-check/', views.quality_prediction, name='quality_prediction'),
    
    # Staff Tasks
    path('my-tasks/', views.my_tasks, name='my_tasks'),
    
    # API endpoints
    path('api/dashboard-data/', views.dashboard_data, name='dashboard_data'),
]