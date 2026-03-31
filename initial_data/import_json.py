import os
import json
import django
from decimal import Decimal

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'portfolioManagement.settings')
django.setup()

from portfolio.models import PortfolioEpic, Feature, FeatureCost


def import_data():
    """ Ai generated script to import data from JSON files into Django models. """

    # 1. Import Epics (Portfolios)
    with open('initial_data/epics.json', 'r') as f:
        epics_data = json.load(f)
        for entry in epics_data:
            if entry['model'] == 'agile_safe.portfolioepic':
                PortfolioEpic.objects.update_or_create(
                    pk=entry['pk'],
                    defaults={
                        'portfolio_name': entry['fields']['name'],
                    }
                )
    print(f"Imported {PortfolioEpic.objects.count()} Portfolios")

    # 2. Import Features
    with open('initial_data/features.json', 'r') as f:
        features_data = json.load(f)
        for entry in features_data:
            if entry['model'] == 'agile_safe.portfoliofeature':
                # Map portfolio_epic to our portfolio fk
                portfolio_id = entry['fields']['portfolio_epic']
                portfolio = PortfolioEpic.objects.get(pk=portfolio_id)
                Feature.objects.update_or_create(
                    pk=entry['pk'],
                    defaults={
                        'portfolio': portfolio,
                        'name': entry['fields']['name'],
                        'description': entry['fields']['description'],
                        'is_contract_signed': entry['fields']['is_contract_signed'],
                    }
                )
    print(f"Imported {Feature.objects.count()} Features")

    # 3. Import Cost Budgets (Debits)
    with open('initial_data/cost_budgets.json', 'r') as f:
        costs_data = json.load(f)
        for entry in costs_data:
            if entry['model'] == 'agile_safe.featurecostbudgetitem':
                feature_id = entry['fields']['portfolio_feature']
                feature = Feature.objects.get(pk=feature_id)
                FeatureCost.objects.update_or_create(
                    pk=entry['pk'],
                    defaults={
                        'feature': feature,
                        'budget_amount': Decimal(str(entry['fields']['budget_amount'])),
                        'hours_amount': Decimal(str(entry['fields']['hours_amount'])),
                        'is_checked': entry['fields']['is_checked'],
                        'description': f"Budget Year {entry['fields']['budget_year']}",
                    }
                )


    print(f"Imported {FeatureCost.objects.count()} Debits")

if __name__ == "__main__":
    import_data()