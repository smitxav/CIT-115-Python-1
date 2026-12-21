# Name: Xavier Smit
# Assignment: Numerology Inheritance
# asks for name and date of birth, validates them
# then prints the reading using the properties
# i liked that super().init ran the parents constructor so the
# child's class didn't have to recalculate any formulas
# shows me how inheritance lets you build on code that already works without changing it.
# i struggled a bit with picking the lifepath description, without using if/elif
# solved this with a dictionary, where each life path number is the key,and its description -> is the value
# as a result, one lookup finds the right one
# a Decorator is a function that wraps another function that adds new behavior or modifies existing behavior
# it lets you write shared code once and reuse it on any function by putting @ and the decorators
# name above the def line. like @property
# i learned how inheritance works, a child class inherits everything from a parent class & it just adds something new
# like 'XS_NumerologyLifePathDetails' adding the life path description

from XS_NumerologyLifePathDetails import NumerologyLifePathDetails

# keeps asking for name until valid input is entered
while True:
    XS_sName = input("Enter name: ").strip()
    # no letter found
    XS_bHasLetter = False

    # assume valid until bad input is found
    XS_bAllowed = True

    # check each char. in the name
    for XS_cChar in XS_sName:
        if XS_cChar.isalpha():
            # found at least 1 letter
            XS_bHasLetter = True
        # not a letter, space, hyphen or apostrophe
        elif XS_cChar not in " -'":
            XS_bAllowed = False
    if XS_bHasLetter and XS_bAllowed:
        break
    print("Name can only contain letters, spaces, hyphens or apostrophes.")

# loops until date entry is mm-dd-yyyy or mm/dd/yyyy (2-2-4 or 2/2/4) is valid
while True:
    XS_sDOB = input("Enter birth date (mm-dd-yyyy): ").strip()
    # treat '/' or '-' the same, then splits.
    # 03/15/1962 or 03-15-1962 = [03, 15, 1962] or 3 parts
    XS_lstParts = XS_sDOB.replace("/", "-").split("-")
    if (len(XS_lstParts) == 3
            and len(XS_lstParts[0]) == 2 and XS_lstParts[0].isdigit()
            and len(XS_lstParts[1]) == 2 and XS_lstParts[1].isdigit()
            and len(XS_lstParts[2]) == 4 and XS_lstParts[2].isdigit()):
        break  # valid date, leave loop
    print("Date must be mm-dd-yyyy or mm/dd/yyyy.")

# creates the child object which runs __init__
XS_oPerson = NumerologyLifePathDetails(XS_sName, XS_sDOB)

# prints each result using the properties
print("Client Name:", XS_oPerson.Name)
print("Client DOB:", XS_oPerson.Birthdate)
print("Life Path:", XS_oPerson.LifePath)
print("Life Path Description:", XS_oPerson.LifePathDescription)
print("Attitude:", XS_oPerson.Attitude)
print("Birthday:", XS_oPerson.BirthDay)
print("Personality:", XS_oPerson.Personality)
print("Power Name:", XS_oPerson.PowerName)
print("Soul:", XS_oPerson.Soul)
