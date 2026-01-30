def age_class():
    while True:
        a=int(input("Enter age (write -1 if you want to stop): "))
        if a==-1:
            break
        if a<18:
            print("Minor")
        elif a<60:
            print("Adult")
        else:
            print("Senior Citizen")