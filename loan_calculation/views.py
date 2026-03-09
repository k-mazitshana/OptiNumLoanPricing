from django.shortcuts import render, redirect
from django.http import HttpResponseRedirect
from .models import LoanApplication, Assumptions, CalibrationPD, CalibrationLGD
from .forms import LoanApplicationForm

from .calculations import costFunds, ecl, regCap, opCost, loanInterest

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

    calib_pd = CalibrationPD.objects.all()
    calib_lgd = CalibrationLGD.objects.all()
    assumptions = Assumptions.objects.all()
    data = [s for s in assumptions]

    for i in calib_pd:
        if i.risk_rating == new_loan.risk_rating:
            if new_loan.b_type == "Retail":
                new_PD = i.retail_pd
            else:
                new_PD = i.corporate_pd
    
    for j in calib_lgd:
        if j.collateral_type == "Uns":
            if new_loan.b_type == "Retail":
                new_LGD = j.retail_LGD
            else:
                new_LGD = j.corporate_LGD

    cfunds = costFunds(jibar=data[0].jibar_rate, liq=data[0].liquidity_prem)
    regCapital = regCap(b3=data[0].basel_3, RoE=data[0].roe)
    opC = opCost(typ=new_loan.b_type, rate=data[0].ret_op_cost, loan=new_loan.loan_amount)
    ecloss = ecl(pd=new_PD, lgd=new_LGD)

    LI = loanInterest(CoF=cfunds, ECL=ecloss, RC=regCapital, OC=opC)
    expected_rev = float(LI)*(new_loan.loan_amount)

    new_loan.client_pd = new_PD
    new_loan.client_lgd = new_LGD
    new_loan.capital_requirement = (float(regCapital))*(new_loan.loan_amount)
    new_loan.interest_rate = LI
    new_loan.expected_revenue = expected_rev
    new_loan.save()

    context = {"new_loan": new_loan}
    return render(request, "loan_calculation/success.html", context)

def tables(request):
    index_id = 0
    data = Assumptions.objects.all()        # Assumptions database table
    pd_data = CalibrationPD.objects.all()   # PD Calibration database table
    lgd_data = CalibrationLGD.objects.all() # LGD Calibration database table
    
    x = [i for i in data]
    y = [j for j in pd_data]
    z = [k for k in lgd_data]

    x[index_id].jibar_rate *= 100
    x[index_id].prime_rate *= 100
    x[index_id].liquidity_prem *= 100
    x[index_id].ret_op_cost *= 100
    x[index_id].corp_op_cost *= 100
    x[index_id].roe *= 100
    x[index_id].coe *= 100
    x[index_id].basel_3 *= 100

    y[index_id].retail_pd *= 100
    y[index_id].corporate_pd *= 100

    z[index_id].retail_LGD *= 100
    z[index_id].corporate_LGD *= 100

    context = {"data": x, "pd_data": y, "lgd_data": z}
    return render(request, "loan_calculation/tables.html", context)

def approved(request):
    total_loans = LoanApplication.objects.all()
    context = {"data": total_loans}
    return render(request, "loan_calculation/loans.html", context)
