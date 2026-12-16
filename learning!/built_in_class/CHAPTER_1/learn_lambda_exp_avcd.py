
def my_handle(f,x):
    return f(x)
def is_even(x):
    return x % 2 == 0
def is_odd(x):
    return x % 2 != 0
def is_prime(x):
    count = 0
    for i in range(1,x+1):
        if x % i == 0:
            count+=1
    return count == 2
def perfect_number(n):
    cac_so_chia_het = []
    for i in range(1,n):
        if n % i == 0:
            cac_so_chia_het.append(i)

    tong_cac_so = sum(cac_so_chia_het)
    if n - tong_cac_so == 0:
        return "so da nhap la perfect number"
    else:
        return "so da nhap ko phai la perfect number"
if __name__ == '__main__':
    print(perfect_number(5))
    print(perfect_number(28))
    print(perfect_number(6))
    print(perfect_number(7))
    r8 = my_handle(lambda x: perfect_number(x),28)
    print(r8)