from django.contrib import admin, messages
from django.db.models import Sum
from .models import PortfolioEpic, Feature, FeatureCost

# --- Inlines ---

class FeatureCostInline(admin.TabularInline):
    model = FeatureCost
    extra = 0
    fields = ('budget_year', 'budget_amount', 'hours_amount', 'is_checked')


class FeatureInline(admin.TabularInline):
    model = Feature
    extra = 0
    show_change_link = True
    fields = ('name', 'is_contract_signed', 'planned_delivery_date')



# --- Admins ---

# from unfold.admin import ModelAdmin

@admin.register(PortfolioEpic)
class PortfolioEpicAdmin(admin.ModelAdmin):
    list_display = ('name', 'epic_type', 'owner', 'get_total_budget', 'get_total_hours', 'sort_order')
    list_filter = ('epic_type', 'owner')
    search_fields = ('name', 'description')
    inlines = [FeatureInline]

    def get_total_budget(self, obj):
        result = FeatureCost.objects.filter(feature__portfolio=obj).aggregate(Sum('budget_amount'))['budget_amount__sum']
        return result or 0
    get_total_budget.short_description = 'Total Budget (€)'

    def get_total_hours(self, obj):
        result = FeatureCost.objects.filter(feature__portfolio=obj).aggregate(Sum('hours_amount'))['hours_amount__sum']
        return result or 0
    get_total_hours.short_description = 'Total Hours'


@admin.register(Feature)
class FeatureAdmin(admin.ModelAdmin):
    list_display = ('name', 'portfolio', 'is_contract_signed', 'planned_delivery_date', 'get_feature_budget')
    list_filter = ('portfolio', 'is_contract_signed', 'planned_delivery_date')
    search_fields = ('name', 'description')
    actions = ['mark_contract_signed']
    inlines = [FeatureCostInline]

    def get_feature_budget(self, obj):
        result = obj.featurecost_set.aggregate(Sum('budget_amount'))['budget_amount__sum']
        return result or 0
    get_feature_budget.short_description = 'Budget (€)'

    @admin.action(description='Mark selected features as contract signed')
    def mark_contract_signed(self, request, queryset):
        updated = queryset.update(is_contract_signed=True)
        self.message_user(request, f'{updated} features were successfully marked as contract signed.')


@admin.register(FeatureCost)
class FeatureCostAdmin(admin.ModelAdmin):
    list_display = ('feature', 'get_portfolio', 'budget_year', 'budget_amount', 'hours_amount', 'is_checked')
    list_filter = ('is_checked', 'budget_year', 'feature__portfolio')
    search_fields = ('feature__name', 'feature__portfolio__name')

    def get_portfolio(self, obj):
        return obj.feature.portfolio
    get_portfolio.short_description = 'Portfolio'
    get_portfolio.admin_order_field = 'feature__portfolio'

    def get_readonly_fields(self, request, obj=None):
        if obj and obj.is_checked:
            # Requirements: gecontroleerde budgetlasten mogen niet meer gewijzigd worden
            return ['feature', 'budget_year', 'budget_amount', 'hours_amount', 'is_checked']
        return super().get_readonly_fields(request, obj)

    def get_form(self, request, obj=None, **kwargs):
        form = super().get_form(request, obj, **kwargs)

        # NICE TO HAVE: Alleen een controller mag de is gecontroleerd vinkje zetten
        is_controller = request.user.groups.filter(name='Controller').exists() or request.user.is_superuser

        if not is_controller:
            if 'is_checked' in form.base_fields:
                form.base_fields['is_checked'].disabled = True
                form.base_fields['is_checked'].help_text = "Only users in 'Controller' group can modify this status."

        return form