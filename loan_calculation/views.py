from django.shortcuts import render, redirect
from django.http import HttpResponseRedirect
from .models import LoanApplication, Assumptions, CalibrationPD, CalibrationLGD
from .forms import LoanApplicationForm

from .calculations import convert

def front(request):
    return render(request, "loan_calculation/front.html")

def index(request):
    if request.method == "POST":
        form = LoanApplicationForm(request.POST)
        if form.is_valid():
            new_loan = form.save()
            return redirect("success", loan_id=new_loan.id)
        else:
            return HttpResponseRedirect("Unsusccessful")
    else:
        form = LoanApplicationForm()
        context = {"form": form}
        return render(request, "loan_calculation/index.html", context)

def success(request, loan_id):
    new_loan = LoanApplication.objects.get(pk=int(loan_id))
    context = {"new_loan": new_loan}
    return render(request, "loan_calculation/success.html", context)

def tables(request):
    data = convert(Assumptions)
    context = {"data": data}
    return render(request, "loan_calculation/tables.html", context)

def approved(request):
    total_loans = LoanApplication.objects.all()
    context = {"data": total_loans}
    return render(request, "loan_calculation/loans.html", context)
