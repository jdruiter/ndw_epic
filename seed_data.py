import os
import django
import random

# Set up Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'portfolioManagement.settings')
django.setup()

from portfolio.models import PortfolioEpic, Feature, FeatureCost
from django.contrib.auth import get_user_model
from django.contrib.auth.models import Group, Permission

User = get_user_model()

def seed_data():

    """ Creates demo data for testing and development purposes. Run this script with: python seed_data.py """

    # Create a superuser: "admin:admin123"
    user, created = User.objects.get_or_create(username='admin')
    if created:
        user.set_password('admin123')
        user.is_staff = True
        user.is_superuser = True
        user.save()
        print("Created superuser: admin / admin123")

    # Create three groups: Owner, Controller, User (default)
    Group.objects.get_or_create(name="Owner")
    Group.objects.get_or_create(name="Controller")
    Group.objects.get_or_create(name="User")


    # Create Portfolio's
    """
    "name": "Portfolio Epic 0",
    "description": "Portfolio epic description 0",
    """
    
    for i in range(0,50):
        
        portfolio, created = PortfolioEpic.objects.get_or_create(
            name=f"Infrastructure Epic {i}",
            defaults={
                'description': f"Portfolio epic description {i}",
                'owner': user,
                'epic_type': random.choice([t[0] for t in PortfolioEpic.EPIC_TYPES])
            }
        )

        # Create the features
        for j in range(0,4):
            feature, created = Feature.objects.get_or_create(
                name=f"Portfolio Feature {i}.{j}",
                portfolio=portfolio,
                defaults={
                    'description': f"Portfolio feature description {i}.{j}",
                }
            )
    
            # Create demo costs for each feature
            for c in range(0,4):
                
                FeatureCost.objects.get_or_create(
                    feature=feature,
                    budget_year = random.randint(2020,2026),
                    defaults={
                        'hours_amount': random.randint(1,200),
                        'budget_amount': random.randint(1000,50000),
                        'is_checked': False,
                    }
                )
                


    print("Seed data created successfully!")

if __name__ == "__main__":
    seed_data()