from django.db import models

class LoanApplication(models.Model):
    borrower_type_choices = {
        "Ret": "retail",
        "Corp": "corporation",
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
    b_type = models.CharField(choices=borrower_type_choices, default="Ret")
    risk_rating = models.IntegerField(choices=Ratings)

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