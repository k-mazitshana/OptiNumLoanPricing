from django.db import models

class LoanApplication(models.Model):
    borrower_type_choices = {
        "Retail": "retail",
        "Corporate": "corporation",
    }

    class Ratings(models.IntegerChoices):
        ONE = 1, "One"
        TWO = 2, "Two"
        THREE = 3, "Three"
        FOUR = 4, "Four"
        FIVE = 5, "Five"
        SIX = 6, "Six"
        SEVEN = 7, "Seven"
        EIGHT = 8, "Eight"
        NINE = 9, "Nine"
        TEN = 10, "Ten"

    loan_amount = models.FloatField()
    tenure = models.IntegerField()
    b_type = models.CharField(choices=borrower_type_choices, default="Retail")
    risk_rating = models.IntegerField(choices=Ratings)

    client_pd = models.DecimalField(null=True, max_digits=6, decimal_places=5)
    client_lgd = models.DecimalField(null=True, max_digits=6, decimal_places=5)
    capital_requirement = models.FloatField(null=True)
    interest_rate = models.DecimalField(null=True, max_digits=6, decimal_places=5)
    expected_revenue = models.FloatField(null=True)

    def __str__(self):
        return f"Loan amount: {self.loan_amount}"

class Assumptions(models.Model):
    jibar_rate = models.DecimalField(max_digits=6, decimal_places=5, db_column="JIBAR Rate", db_comment="The Johannesburg Interbank Average Rate.")
    prime_rate = models.DecimalField(max_digits=6, decimal_places=5, db_column="Prime Rate", db_comment="The prime lending rate as set out by the reserve bank.")
    liquidity_prem = models.DecimalField(max_digits=6, decimal_places=5, db_column="Liquidity Premium")
    ret_op_cost = models.DecimalField(max_digits=6, decimal_places=5, db_column="Retail Operating Cost")
    corp_op_cost = models.DecimalField(max_digits=6, decimal_places=5, db_column="Corporate Operating Cost")
    roe = models.DecimalField(max_digits=6, decimal_places=5, db_column="Target RoE", db_comment="The companies target Return on Equity for available assets.")
    coe = models.DecimalField(max_digits=6, decimal_places=5, db_column="Cost of Equity")
    basel_3 = models.DecimalField(max_digits=6, decimal_places=5, db_column="Basel III", db_comment="Basel III accord capital requirement as set out by the BCBS after the 2008 global financial crisis.")

    def __str__(self):
        return f"Assumptions and parameters: id = {self.id}"

class CalibrationPD(models.Model):
    risk_rating = models.IntegerField()
    retail_pd = models.DecimalField(max_digits=7, decimal_places=6)
    retail_portfolio_count = models.IntegerField()
    corporate_pd = models.DecimalField(max_digits=7, decimal_places=6)
    corporate_portfolio_count = models.IntegerField()

    def __str__(self):
        return f"Calibration PD: Risk Rating {self.risk_rating}"

class CalibrationLGD(models.Model):
    collateral_type_choices = {
        "Mix": "mixed",
        "Prop": "property",
        "Uns": "unsecured",
        "Veh": "Vehicle",
    }

    collateral_type = models.CharField(choices=collateral_type_choices, default="Uns")
    retail_LGD = models.DecimalField(max_digits=7, decimal_places=6)
    retail_portfolio_count = models.IntegerField()
    corporate_LGD = models.DecimalField(max_digits=7, decimal_places=6)
    corporate_portfolio_count = models.IntegerField()

    def __str__(self):
        return f"Calibration LGD: Collateral Type is {self.collateral_type}"
