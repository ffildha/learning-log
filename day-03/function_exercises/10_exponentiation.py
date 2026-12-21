# Return base raised to the given exponent (default exponent is 2).

def expo(base,exponent=2):
    return base**exponent
base=int(input("enter the base number:"))
exponent=input("enter the exponent number:")
if exponent=="":
    print(base,"raised to the power of 2 is:", expo(base))
else:
    print(base,"rased to the power of ",exponent,"is:", expo(base, int(exponent)))