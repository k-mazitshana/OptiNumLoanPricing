from django.shortcuts import render, redirect
from django.http import HttpResponseRedirect
from .models import LoanApplication
from .forms import LoanApplicationForm

def front(request):
    return render(request, "loan_calculation/front.html")

def index(request):
    if request.method == "POST":
        form = LoanApplicationForm(request.POST)
        if form.is_valid():
            new_loan = form.save()
            return redirect("success", loan=new_loan)
        else:
            return HttpResponseRedirect("Unsusccessful")
    else:
        form = LoanApplicationForm()
        context = {"form": form}
        return render(request, "loan_calculation/index.html", context)

def success(request, loan):
    data = loan
    return render(request, "loan_calculation/success.html", {"data": data})

def tables(request):
    return render(request, "loan_calculation/tables.html")

