def divide(dividend,divisor):
    sign=(-1 if((dividend<0)^(divisor<0))else 1)
    dividend=abs(dividend)
    divisor=abs(divisor)

    quotient=0
    temp=0