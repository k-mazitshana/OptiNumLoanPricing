from django.contrib import admin

from .models import LoanApplication, Assumptions, CalibrationPD, CalibrationLGD

admin.site.register(LoanApplication)
admin.site.register(Assumptions)
admin.site.register(CalibrationPD)
admin.site.register(CalibrationLGD)