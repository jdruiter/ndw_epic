from django.urls import path
from . import views

app_name = 'portfolio'

urlpatterns = [
    path('', views.PortfolioListView.as_view(), name='portfolio_list'),
    path('<int:pk>/', views.PortfolioDetailView.as_view(), name='portfolio_detail'),
]