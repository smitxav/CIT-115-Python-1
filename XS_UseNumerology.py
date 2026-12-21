# Name: Xavier Smit
# Assignment: Classes and Numerology
# UseNumerology.py asks for name and date of birth, validates them
# Then prints the reading & uses a while loop that stops
# when the input is valid.
from XS_Numerology import Numerology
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
        break # valid date, leave loop
    print("Date must be mm-dd-yyyy or mm/dd/yyyy.")

# creates numerology object which runs __init__
XS_oPerson = Numerology(XS_sName, XS_sDOB)

# call each get method and prints results
print("Client Name:", XS_oPerson.getName())
print("Client DOB:", XS_oPerson.getBirthdate())
print("Life Path:", XS_oPerson.getLifePath())
print("Attitude:", XS_oPerson.getAttitude())
print("Birthday:", XS_oPerson.getBirthDay())
print("Personality:", XS_oPerson.getPersonality())
print("Power Name:", XS_oPerson.getPowerName())
print("Soul:", XS_oPerson.getSoul())
