from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from food_app.models import *
from datetime import date, timedelta

class Command(BaseCommand):
    help = 'Seed the database with sample data'

    def handle(self, *args, **kwargs):
        # Create categories
        categories = [
            {'name': 'Fruits', 'description': 'Fresh and processed fruits'},
            {'name': 'Vegetables', 'description': 'Fresh and processed vegetables'},
            {'name': 'Dairy', 'description': 'Milk and dairy products'},
            {'name': 'Meat', 'description': 'Meat and poultry products'},
            {'name': 'Grains', 'description': 'Cereals and grain products'},
        ]
        
        for cat_data in categories:
            category, created = FoodCategory.objects.get_or_create(**cat_data)
            if created:
                self.stdout.write(f'Created category: {category.name}')

        # Create staff users
        staff_users = [
            {'username': 'staff1', 'email': 'staff1@example.com', 'first_name': 'John', 'last_name': 'Doe'},
            {'username': 'staff2', 'email': 'staff2@example.com', 'first_name': 'Jane', 'last_name': 'Smith'},
        ]
        
        for user_data in staff_users:
            user, created = User.objects.get_or_create(
                username=user_data['username'],
                defaults={
                    'email': user_data['email'],
                    'first_name': user_data['first_name'],
                    'last_name': user_data['last_name']
                }
            )
            if created:
                user.set_password('password123')
                user.save()
                UserProfile.objects.create(user=user, user_type='staff', department='Processing')
                self.stdout.write(f'Created staff user: {user.username}')

        self.stdout.write(
            self.style.SUCCESS('Successfully seeded database with sample data')
        )