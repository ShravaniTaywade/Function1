num = int(input("Enter your Age :"))

def voting_eligiblity(age):
    if(age>=18):
        print("Person of this age",age,"is eligible for Voting")

    else:
        print("Not eligible for Voting")

voting_eligiblity(num)
