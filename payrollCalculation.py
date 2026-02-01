state_tax = 0.056
federal_tax = 0.079

def payrollCalculation():
    return grossPay, netPay

def grossPay(hoursWorked,hourlyRate):
    if hoursWorked <= 40:
        return hoursWorked * hourlyRate
    else:
        overtimeHours = hoursWorked - 40
        overtimePay = overtimeHours * (hourlyRate * 1.5)
        regularPay = 40 * hourlyRate
        return regularPay + overtimePay

def totalTax(grossPay):
    return grossPay * (state_tax + federal_tax)

def netPay(grossPay, totalTax): 
    return grossPay - totalTax