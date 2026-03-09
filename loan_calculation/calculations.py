#Statistics and plotting packages
import numpy as np
import pandas as pd
from .models import Assumptions

#------ Convert decimal rates to percentage -------#
def convert(table):
    rate_names = ["jibar_rate", "prime_rate", "liquidity_prem", "ret_op_cost", "corp_op_cost", "roe", "coe", "basel_3"]
    index_id = 0

    data = table.objects.all()
    x = [i for i in data]

    for name in rate_names:
        x[index_id].name *= 100

    return x

#------- Define functions to calculate Interest Rate -------#
def costFunds(jibar, liq):
    #This function calculates the cost of funds parameter of the interest rate.
    #The two parameters used are the JIBAR rate and Liquidity rate.
    cf = jibar + liq
    return cf

def ecl(pd, lgd, ead=1):
    #This function calculates the Expected Credit Loss parameter of the interest rate.
    #The parameters used are probability of default (PD)
    #Loss Given Default (LGD) and Exposure at Default (EAD)
    el = pd*lgd*ead
    return el

def regCap(b3, RoE, RWA=1):
    #This function calculates the regulatory capital requirement parameter of the interest rate.
    #The parameters used are Basel III accord capital requirement (b3),
    #Target Return on Equity (RoE) and the Risk Weighted Asset ratio (RWA)
    rc = RWA*b3*RoE
    return rc

def opCost(typ, rate, loan, init_charge=3500):
    #This function calculates the operating cost parameter of the interest rate.
    #The parameters used are the type of client (Retail or Corporate),
    #rate charged (rate), loan amount in rands (loan) and the initial rand value charged.
    if typ == "retail":
        rate_rand = rate*loan
        total_val = rate_rand + init_charge
        oc = total_val/loan
        return oc
    else:
        oc = rate
        return oc


#Final Interest Rate calculation function
def loanInterest(CoF, ECL, RC, OC):
    #Where CoF stands for: Cost of funds, ECL: Expected Credit Loss
    #RC: Regulatory Capital requirement, and OC: Operating Cost.
    IR = CoF + ECL + RC + OC
    return IR

cfunds = costFunds(jibar=0.0825, liq=0.015)
ecloss = ecl(pd=0.05, lgd=0.12)
regCapital = regCap(b3=0.07, RoE=0.15)
opC = opCost(typ="retail", rate=0.005, loan=100000)

LI = loanInterest(CoF=cfunds, ECL=ecloss, RC=regCapital, OC=opC)

#print(f"The Cost of Funds rate is: {cfunds*100}%")
#print(f"Expected Credit Loss: {ecloss*100}%")
#print(f"Regulatory Capital requirement: {regCapital*100}%")
#print(f"Operating Cost interest rate: {opC*100}%")
#print(f"The final loan interest: {LI*100}%")
