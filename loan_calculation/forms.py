from django.forms import ModelForm
from .models import LoanApplication

class LoanApplicationForm(ModelForm):
    class Meta:
        model = LoanApplication
        fields = ["loan_amount", "tenure", "b_type", "risk_rating"]