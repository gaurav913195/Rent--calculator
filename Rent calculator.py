Rent = float(input("Enter Your Room Rent :- "))
Roommate = int(input("How many of you live together? :- "))
Electric_Unit = float(input("Enter Your Use Electric Unit :- "))
Electric_unit_charge = float(input("Enter Your Area Electric Unit Charge :- "))
Food_Snacks = float(input("Enter Your Food Charge :- "))

print()
print("-" * 4, " RENT CALCULATOR ", "-" * 4)
print("Total Rent :- ", Rent)
if Roommate > 0:
    print("Per Person Rent :- ", Rent / Roommate)

print()
electric_calculation_total = Electric_Unit * Electric_unit_charge
print("Total Electric Charge :- ", electric_calculation_total)
if Roommate > 0:
    print("Per Person Electric Charge :- ", electric_calculation_total / Roommate)

print()
print("Total Food Charge :- ", Food_Snacks)
if Roommate > 0:
    print("Per Person Charge :- ", Food_Snacks / Roommate)

person = {}
while True:
    name = input("\nEnter Person Name (press Enter to stop) :- ")
    # () lagana zaroori hai taaki whitespace remove ho kar empty string check ho sake
    if name.strip() == "":
        break

    investment_input = input("Enter Your Investment (comma separated) :- ").strip()
    if investment_input == "":
        investment = []
    else:
        investment = [float(i.strip()) for i in investment_input.split(",") if i.strip() != ""]

    person[name.strip()] = investment

total_investment = 0
for p_name, p_investment in person.items():
    person_total = sum(p_investment)
    total_investment += person_total
    print(p_name, "Total Investment:", person_total)

total_person = len(person)
if total_person > 0:
    equal_share = total_investment / total_person
    print("\nTotal Investment:", total_investment)
    print("Total Person:", total_person)
    print("Equal Share:", equal_share)
else:
    print("\nNo Person Added")