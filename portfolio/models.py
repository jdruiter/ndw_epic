from django.db import models
from django.utils import timezone
from django.contrib.auth import get_user_model
from django.core.exceptions import ValidationError

User = get_user_model()


class TimestampModel(models.Model):
    """ Class for all models to keep timestamps """
    created_at = models.DateTimeField(default=timezone.now, editable=False)
    updated_at = models.DateTimeField(default=timezone.now)

    class Meta:
        abstract = True

    def save(self, *args, **kwargs):
        self.updated_at = timezone.now()
        super().save(*args, **kwargs)



class PortfolioEpic (TimestampModel):      
    
    EPIC_TYPES = [
        ('NEW', 'New'), 
        ('FUNNEL', 'Funnel'), 
        ('REVIEWING', 'Reviewing'),
        ('ANALYZING', 'Analyzing'),
        ('OGB_PARTNER', 'OGB / Partner'), 
        ('BACKLOG', 'Backlog'), 
        ('IMPLEMENTING_MVP', 'Implementing MVP'),
        ('IMPLEMENTING_PERSEVERE', 'Implementing Persevere'),
        ('GOING_CONCERN', 'Going concern'),
        ('CANCELLED', 'Cancelled'), 
        ('OUT_OF_PRODUCTION', 'Out of production'),
    ]
       
    """ Portfolio epics """    
    owner = models.ForeignKey(User, blank=True, null=True, default=None, on_delete=models.SET_NULL)

    name = models.CharField(max_length=255, unique=True)
    description = models.TextField(blank=True, max_length=5000)
    epic_type = models.CharField(blank=True, choices=EPIC_TYPES, default="")    
    sort_order = models.IntegerField(default=0)

    def __str__(self): 
        return self.name

    class Meta:
        verbose_name = "Portfolio Epic"
        verbose_name_plural = "Portfolio Epics"


class Feature(TimestampModel): 
    """ Portfolio features """

    portfolio = models.ForeignKey(PortfolioEpic, on_delete=models.CASCADE)

    name = models.CharField(max_length=255)
    description = models.TextField(blank=True, max_length=5000)
    planned_delivery_date = models.DateField(blank=True, null=True)
    is_contract_signed = models.BooleanField(blank=True, default=False)

    sort_order = models.IntegerField(default=0)


    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Portfolio Feature"
        verbose_name_plural = "Portfolio Features"


class FeatureCost(TimestampModel): 
    """Kosten van features """
        
    feature = models.ForeignKey(Feature, on_delete=models.CASCADE)
    budget_year = models.IntegerField(null=True, blank=True)
    budget_amount = models.IntegerField(null=True, blank=True)
    hours_amount = models.IntegerField(null=True, blank=True)
    is_checked = models.BooleanField(blank=True, default=False)

    def clean(self):
        # Requirements: een budget last kan alleen gemarkeerd worden als gecontroleerd als zowel de uren als het geld bedrag ingevuld zijn
        if self.is_checked:
            if self.budget_amount is None or self.hours_amount is None:
                raise ValidationError("A budget item can only be marked as checked if both hours and budget amount are filled.")
        
        # Requirements: budget lasten die gecontroleerd zijn mogen niet langer gewijzigd worden
        if self.pk:
            original = FeatureCost.objects.get(pk=self.pk)
            if original.is_checked:
                 # Check if any fields changed (except maybe is_checked itself if allowed to uncheck, 
                 # but requirement says they shouldn't be modified anymore)
                 if (self.budget_amount != original.budget_amount or 
                     self.hours_amount != original.hours_amount or
                     self.budget_year != original.budget_year or
                     self.feature != original.feature):
                     raise ValidationError("Checked budget items cannot be modified.")

    def __str__(self):
        return f"Cost: {self.budget_amount} (Year {self.budget_year}) for {self.feature.name}"

    class Meta:
        verbose_name = "Budget Cost (Debit)"
        verbose_name_plural = "Budget Costs (Debits)"


