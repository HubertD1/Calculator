"""Complete this function for the SCCM4910 coursework.

Place this file beside your existing lab calculator.py. The runner and
file handling are supplied; write your own processing logic and tests.
"""

from calculator import add, subtract, multiply, divide
import math


def process_calculation(operation, a_text, b_text):
	
    """Return (status, result, error_code) for one calculation.

    Inputs are strings. Trim whitespace and use the four imported lab functions.
    Success: ("OK", numeric_result, "").
    The error_code is empty on success because there is no error to report.
    Error: ("ERROR", "", error_code).

    Check errors in order: UNKNOWN_OPERATION, INVALID_NUMBER, DIVISION_BY_ZERO.
    See the brief for the full contract. You may add small helper functions.
    """

    #im coding here

    #operator check
    TrimmedOperation = operation.strip()
    if TrimmedOperation not in ("add", "subtract", "multiply", "divide"):
        return "ERROR", "", "UNKNOWN_OPERATION"

    #invalid number checks
    try:
        a = float(a_text.strip())
        b = float(b_text.strip())
    except ValueError:
        return "ERROR", "", "INVALID_NUMBER"

    if a > 1000 or a < -1000 or b > 1000 or b < -1000:
        return "ERROR", "", "INVALID_NUMBER"

    if (len(a_text.strip().partition(".")[2])) > 3 or (len(b_text.strip().partition(".")[2])) > 3:
        return "ERROR", "", "INVALID_NUMBER"

    if not math.isfinite(a) or not math.isfinite(b):
        return "ERROR", "", "INVALID_NUMBER"
    
    #perform calculation
    if TrimmedOperation == "add":
        return "OK", add(a, b), ""

    if TrimmedOperation == "subtract":
        return "OK", subtract(a, b), ""

    if TrimmedOperation == "multiply":
        return "OK", multiply(a, b), ""

    if TrimmedOperation == "divide":
        if b == 0:
            return "ERROR", "", "DIVISION_BY_ZERO"
        return "OK", divide(a, b), ""

