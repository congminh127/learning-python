def giai_phuong_trinh(a, b):
    if a == 0 and b == 0:
        return "infinitte solutions"
    elif a == 0 and b != 0:
        return "no solutions"
    else:
        return -b / a


def print_data(value):
    print(value)


def calc_gpa(on_going, midterm, final):
    try:
        gpa = (on_going * 0.3
               + midterm * 0.2
               + final * 0.5)
        return gpa
    except ValueError:
        print("ValueError")


def pass_or_fail(gpa):
    if gpa >= 5:
        return "Q"
    else:
        return "T"


def pass_or_fail_advance(on_going, midterm, final):
    gpa = calc_gpa(on_going, midterm, final)
    if on_going < 2 or midterm < 2 or final < 2:
        return "dong tien hoc lai"
    return pass_or_fail(gpa)


c = 9999


def scope_variable(a, b):
    global c
    c = a + b

    print("c in:", c)


def tax_ammount(income, tax_rate=0.1):
    tax_ammount = income * tax_rate
    return tax_ammount

def gpa_status(on_going, midterm, final):
    gpa = calc_gpa(on_going, midterm, final)
    status = pass_or_fail_advance(on_going, midterm, final)
    return gpa, status

if __name__ == "__main__":
    # test_1
    a = 5
    b = 3
    print(f"{a}x + {b} = 0")
    print("ket qua:", giai_phuong_trinh(a, b))
    value = 5
    print_data(value)
    print(gpa_status(10, 10, 1.5))