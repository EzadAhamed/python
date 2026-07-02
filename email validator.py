def mail(email):
    if "@" in email and "." in email.split("@")[-1]:
        print("Valid email")
    else:
        print("Invalid email")

mail1 = input("Enter Your Mail: ")
mail(mail1)