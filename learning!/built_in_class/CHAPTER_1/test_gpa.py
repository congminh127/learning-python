from giai_phuong_trinh import calc_gpa, print_data, pass_or_fail, pass_or_fail_advance

midterm = 5
on_going = 6
final = 1
Gpa = calc_gpa(midterm, on_going, final)
x = print_data(Gpa)
print("x=", x)
status = pass_or_fail(Gpa)
print("status=", status)
print("advance_status", pass_or_fail_advance(midterm, on_going, final))
