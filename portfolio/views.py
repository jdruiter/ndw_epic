from django.views.generic import ListView, DetailView
from django.db.models import Sum
from .models import PortfolioEpic, Feature, FeatureCost

class PortfolioListView(ListView):
    model = PortfolioEpic
    template_name = 'portfolio/portfolio_list.html'
    context_object_name = 'portfolios'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        for portfolio in context['portfolios']:
            # Template expects total_debits, total_credits, and balance
            costs = FeatureCost.objects.filter(feature__portfolio=portfolio).aggregate(
                total_debits=Sum('budget_amount')
            )
            portfolio.total_debits = costs['total_debits'] or 0
            portfolio.total_credits = 0  # No Credit model
            portfolio.balance = 0 - portfolio.total_debits
        return context


class PortfolioDetailView(DetailView):
    model = PortfolioEpic
    template_name = 'portfolio/portfolio_detail.html'
    context_object_name = 'portfolio'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        portfolio = self.get_object()
        
        # Get features with their budget and hour totals
        # Template expects feature.debits.all, feature.credits.all, feature.total_debits, feature.total_credits, feature.balance
        features = Feature.objects.filter(portfolio=portfolio)
        for feature in features:
            costs = feature.featurecost_set.aggregate(
                total_debits=Sum('budget_amount')
            )
            feature.total_debits = costs['total_debits'] or 0
            feature.total_credits = 0
            feature.balance = 0 - feature.total_debits
            feature.debits = feature.featurecost_set.all()
            
        context['features'] = features
        
        # Total for the whole portfolio
        portfolio_costs = FeatureCost.objects.filter(feature__portfolio=portfolio).aggregate(
            total_debits=Sum('budget_amount')
        )
        context['total_debits'] = portfolio_costs['total_debits'] or 0
        context['total_credits'] = 0
        context['total_balance'] = 0 - (portfolio_costs['total_debits'] or 0)
        
        return context
