from django.contrib import admin

from .models import LoanApplication, Assumptions

admin.site.register(LoanApplication)
admin.site.register(Assumptions)