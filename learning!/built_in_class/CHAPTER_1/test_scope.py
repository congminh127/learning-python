from giai_phuong_trinh import scope_variable, c

print("c before inside", c)
a = 5
b = 8
help(scope_variable)
scope_variable(a, b)
print("c after inside", c)

e = 100
def fn_scope(a,b):
    global e
    e = a +b
    print(e)
print("before",e)
fn_scope(a,b)
print("after",e)