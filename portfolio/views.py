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
            # Calculate total budget and hours for each portfolio
            costs = FeatureCost.objects.filter(feature__portfolio=portfolio).aggregate(
                total_budget=Sum('budget_amount'),
                total_hours=Sum('hours_amount')
            )
            portfolio.total_budget = costs['total_budget'] or 0
            portfolio.total_hours = costs['total_hours'] or 0
        return context


class PortfolioDetailView(DetailView):
    model = PortfolioEpic
    template_name = 'portfolio/portfolio_detail.html'
    context_object_name = 'portfolio'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        portfolio = self.get_object()
        
        # Get features with their budget and hour totals
        features = Feature.objects.filter(portfolio=portfolio)
        for feature in features:
            costs = feature.featurecost_set.aggregate(
                total_budget=Sum('budget_amount'),
                total_hours=Sum('hours_amount')
            )
            feature.total_budget = costs['total_budget'] or 0
            feature.total_hours = costs['total_hours'] or 0
            
        context['features'] = features
        
        # Total for the whole portfolio
        portfolio_costs = FeatureCost.objects.filter(feature__portfolio=portfolio).aggregate(
            total_budget=Sum('budget_amount'),
            total_hours=Sum('hours_amount')
        )
        context['portfolio_total_budget'] = portfolio_costs['total_budget'] or 0
        context['portfolio_total_hours'] = portfolio_costs['total_hours'] or 0
        
        return context