"""Complete this function for the SCCM4910 coursework.

Place this file beside your existing lab calculator.py. The runner and
file handling are supplied; write your own processing logic and tests.
"""

from calculator import add, subtract, multiply, divide


def process_calculation(operation, a_text, b_text):
    """Return (status, result, error_code) for one calculation.

    Inputs are strings. Trim whitespace and use the four imported lab functions.
    Success: ("OK", numeric_result, "").
    The error_code is empty on success because there is no error to report.
    Error: ("ERROR", "", error_code).

    Check errors in order: UNKNOWN_OPERATION, INVALID_NUMBER, DIVISION_BY_ZERO.
    See the brief for the full contract. You may add small helper functions.
    """
    a=0
    b=0
    r=0

    if operation == "add":
        #Will try to convert the field to a float, if this doesn't work then the float raises an error which is returned to the runner
        try:
            a=float(a_text)
            b=float(b_text)
        except ValueError:
            return("ERROR", "", "INVALID_NUMBER")
        else:
            #will then do the operation and output the result to the runner
            r = add(a,b)
            return("OK", r, "")

        
    elif operation == "subtract":
        #Will try to convert the field to a float, if this doesn't work then the float raises an error which is returned to the runner
        try:
            a=float(a_text)
            b=float(b_text)
        except ValueError:
            return("ERROR", "", "INVALID_NUMBER")
        else:
            #will then do the operation and output the result to the runner
            r = subtract(a,b)
            return("OK", r, "")

        
    elif operation == "multiply":
                #Will try to convert the field to a float, if this doesn't work then the float raises an error which is returned to the runner
        try:
            a=float(a_text)
            b=float(b_text)
        except ValueError:
            return("ERROR", "", "INVALID_NUMBER")
        else:
            #will then do the operation and output the result to the runner
            r = multiply(a,b)
            return("OK", r, "")

        
    elif operation == "divide":
        #Will try to convert the field to a float, if this doesn't work then the float raises an error which is returned to the runner
        try:
            a=float(a_text)
            b=float(b_text)
        except ValueError:
            return("ERROR", "", "INVALID_NUMBER")
        else:
            if a==0 or b==0:
                #checks if either of the inputs are 0, as this will cause an error if they are found to be then an error is raised
                return("ERROR", "", "DIVISION_BY_ZERO")
            else:
                r=divide(a,b)
                return("OK", r, "")

        
    else:
        return ("ERROR", "", "UNKNOWN_OPERATION")