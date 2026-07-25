def main():
    greeting=input("greeting:" )
    greeting=greeting.lower().strip()
    if greeting.startswith("hello"):
        print("$0")
    elif greeting.startswith('h') and not greeting.startswith("hello"):
        print("$20")
    else:
        print("$100")
main()