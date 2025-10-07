def main():
    print("Conversion of US Dollars to Pounds")
    print()
    
    dollars=eval(input("Enter amount in dollars:"))
    
    pounds = convert_to_pounds(dollars)
    
    print("That is ",pounds,"pounds.")
    
convert_to_pounds= lambda dollars : dollars *0.74

main() 