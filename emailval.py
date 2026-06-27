e_list = []  

def V_add(x):
    a = x.find(".")
    b = x.find("@")

    if a == -1 or b == -1:
        print("Invalid")
    else:
        print("EMAIL is valid")
        e_list.append(x)   # keep valid email

def main():
    print("This program will try to validate your email")
    while True:
        print("Email will only be valid if you use '@' and '.'")
        x = input("What is your Email? ")
        V_add(x)

        w = input("Do you want to get access? yes/no ").lower()
        if w == "no":
            continue
        elif w == "yes":
            q = input("What is the password for access? ").title()
            if q == "Meow":
                print("Valid emails collected:", e_list)
                break

if __name__ == "__main__":
    main()
      
