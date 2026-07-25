def main():
    Expression=input("Expression: ")

    x, y, z=Expression.split()

    x=int(x)
    z=int(z)

    if y=="+":
        results=(x+z)
    elif y=="-":
        results=(x-z)
    elif y=="*":
        results=(x*z)
    elif y=="/":
        results=(x/z)

    print(f"{results:.1f}")
    


main()