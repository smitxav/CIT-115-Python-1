# Name: Xavier Smit
# Assignment: Password Validator
# Reflection: I liked the premise of understanding password validation
# in code, really deepens what actually goes on when interacting with a GUI
# i learned to collect all error messages an display them all at once
# i learned that converting strings to the same case is an easy way into comparison
# Case sensetivity, i had to sharpen up a little bit as i learned that code like
# startswith("Pass") would not cath an entry like 'PasSw0rd'
# Getting the initials out of the full name was a bit tricky until I
# figured out how to loop through the name and find the space.

# prompts for the user's first and last name (and keeps asking until valid).
# Keeps asking for a password until it accepts input.

# CONSTANTS
SPECIAL_CHAR = ":!@#$%^"
MINI_LEN = 8   # shortest allowed password
MAXI_LEN = 12  # longest allowed password


# Returns True if the password is between 8 and 12 characters
def checkLength(sPasswordXS):
    iLenXS = len(sPasswordXS)
    return iLenXS >= MINI_LEN and iLenXS <= MAXI_LEN


# Returns True if the password does not start with "pass"
def checkStart(sPasswordXS):
    return not sPasswordXS.lower().startswith("pass")


# Returns True if there is at least one uppercase letter
def haveUpper(sPasswordXS):
    for sCharXS in sPasswordXS:
        if sCharXS.isupper():
            return True
    return False


# Returns True if there is at least one lowercase letter
def haveLower(sPasswordXS):
    for sCharXS in sPasswordXS:
        if sCharXS.islower():
            return True
    return False


# Returns True if there is at least one number
def haveNumber(sPasswordXS):
    for sCharXS in sPasswordXS:
        if sCharXS.isdigit():
            return True
    return False


# Returns True if there is at least one special character
def haveSpecial(sPasswordXS):
    for sCharXS in sPasswordXS:
        if sCharXS in SPECIAL_CHAR:
            return True
    return False


# Returns True if the password DOES contain the user's initials (any capitalization)
def haveInitials(sPasswordXS, sInitialsXS):
    return sInitialsXS.upper() in sPasswordXS.upper()


# Returns a list of characters that appear more than once and how many times
def findRepeats(sPasswordXS):
    sLowerXS = sPasswordXS.lower()
    lRepeatsXS = []
    sCheckedXS = ""  # characters already counted, so each is only reported once

    for sCharXS in sLowerXS:
        if sCharXS not in sCheckedXS:
            sCheckedXS = sCheckedXS + sCharXS

            # count how many times this character shows up
            iCountXS = 0
            for sOtherXS in sLowerXS:
                if sOtherXS == sCharXS:
                    iCountXS = iCountXS + 1

            if iCountXS > 1:
                lRepeatsXS.append(sCharXS + ": " + str(iCountXS) + " times")

    # an empty list means no repeats
    return lRepeatsXS


# Keeps asking until the name is a first and last name has a space between them
def getName():
    while True:
        # .strip() removes spaces at the start and end
        sNameXS = input("Enter your first and last name: ").strip()

        # count the spaces in the name
        iSpacesXS = 0
        for sCharXS in sNameXS:
            if sCharXS == " ":
                iSpacesXS = iSpacesXS + 1

        if iSpacesXS == 0:
            print("Error: Please put a space between your first and last name (example: Jane Doe)")
        elif iSpacesXS > 1:
            print("Error: Please enter exactly one first name and one last name")
        else:
            return sNameXS


# Returns the first letter of the first name and the first letter of the last name
def getInitials(sNameXS):
    sInitialsXS = sNameXS[0]

    # the last name starts right after the space
    for iIndexXS in range(len(sNameXS)):
        if sNameXS[iIndexXS] == " ":
            sInitialsXS = sInitialsXS + sNameXS[iIndexXS + 1]

    return sInitialsXS


def main():
    sNameXS = getName()
    sInitialsXS = getInitials(sNameXS)

    # keep asking until a valid password is entered
    while True:
        sPasswordXS = input("Enter your desired password: ")
        lErrorsXS = []

        # check every condition and store error messages
        if not checkLength(sPasswordXS):
            lErrorsXS.append("Password must be between 8 and 12 characters")
        if not checkStart(sPasswordXS):
            lErrorsXS.append("Password can't start with Pass")
        if not haveUpper(sPasswordXS):
            lErrorsXS.append("Password must contain at least 1 uppercase letter")
        if not haveLower(sPasswordXS):
            lErrorsXS.append("Password must contain at least 1 lowercase letter")
        if not haveNumber(sPasswordXS):
            lErrorsXS.append("Password must contain at least 1 number")
        if not haveSpecial(sPasswordXS):
            lErrorsXS.append("Password must contain at least 1 of these special characters: : ! @ # $ % ^")

        # password must not contain the user's initials
        if haveInitials(sPasswordXS, sInitialsXS):
            lErrorsXS.append("Password must not contain user initials")

        # check for repeated characters
        lRepeatsXS = findRepeats(sPasswordXS)
        if len(lRepeatsXS) > 0:
            lErrorsXS.append("These characters appear more than once")

        # no errors means the password is valid
        if len(lErrorsXS) == 0:
            print("Password is valid and OK to use")
            break

        # print every error; for repeats, also print each character and its count
        for sErrorXS in lErrorsXS:
            print(sErrorXS)
            if sErrorXS == "These characters appear more than once":
                for sRepeatXS in lRepeatsXS:
                    print(sRepeatXS)
        print()

main()