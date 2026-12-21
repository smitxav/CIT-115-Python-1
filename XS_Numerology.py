# Name: Xavier Smit
# Assignment: Classes and Numerology
# Reflection: i liked how the class held all the data and calculations,
# while the other program only had to call the 'get' methods.
# I struggled with __reduceNumber. it started by using recursion where the method called
# itself until one digit was left, so i changed it to a while loop that keeps adding
# until the total is 9 or less (or one digit)
# before i learned to use .isalpha() , i would have had to check each char. against the
# entire alphabet making my code longer
# in my real estate analyzer program, i could have put the reading, validation
# and calculations in a class so the main program only handles printing
# I struggled with accepting dates typed with either / or - . I solved it
# by replacing the / with a - before splitting, so both formats split into
# the same three parts and only need one check.
# takes a persons name & date of birth and calculates the six numerology
# numbers, 3 from birthdate and 3 from name

class Numerology:

    # calculates the six numbers and saves them in private variables
    def __init__(self, XS_sName, XS_sDOB):
        self.__XS_sName = XS_sName.upper()  #save in uppercase to match grid
        self.__XS_sDOB = XS_sDOB

        # DATE: removes / and - so only the 8 digits are left
        # Example: 03/15/1962 = 03151962
        XS_sDigits = XS_sDOB.replace("/", "").replace("-", "")
        XS_iDateTotal = 0       # all digits in the date (Life Path)
        XS_iMonthDayTotal = 0   # digits of month and day (Attitude)
        for XS_iIndex in range(len(XS_sDigits)):
            XS_iDigit = int(XS_sDigits[XS_iIndex])
            XS_iDateTotal += XS_iDigit
            if XS_iIndex < 4:   # first 4 digits are mm and dd
                XS_iMonthDayTotal += XS_iDigit

        # NAME: adds vowels (Soul) and consonants (Personality)
        XS_iVowelTotal = 0
        XS_iConsonantTotal = 0
        for XS_cLetter in self.__XS_sName:
            if XS_cLetter in "AEIOU":
                XS_iVowelTotal += self.__convertCharToInteger(XS_cLetter)
            else:
                # spaces, hyphens and apostrophes count as 0
                XS_iConsonantTotal += self.__convertCharToInteger(XS_cLetter)

        # Life Path: all digits in the date (reduced).
        self.__XS_iLifePath = self.__reduceNumber(XS_iDateTotal)
        # Birth Day: digits of the day only (reduced).
        self.__XS_iBirthDay = self.__reduceNumber(int(XS_sDigits[2:4]))
        # Attitude: digits of month and day (reduced).
        self.__XS_iAttitude = self.__reduceNumber(XS_iMonthDayTotal)
        # Soul: vowel total (reduced).
        self.__XS_iSoul = self.__reduceNumber(XS_iVowelTotal)
        # Personality: consonant total (reduced).
        self.__XS_iPersonality = self.__reduceNumber(XS_iConsonantTotal)
        # Power Name: Soul & Personality (reduced).
        self.__XS_iPowerName = self.__reduceNumber(self.__XS_iSoul
                                                   + self.__XS_iPersonality)

    # PRIVATE: letter conversion, letter values from 1 to 9
    # ord() gives the letter's ASCII number (A = 65), minus 65, % 9, + 1
    # Example: A = 1, J = 1, S = 1 ... I = 9, R = 9
    # anything that's not a letter returns 0
    def __convertCharToInteger(self, XS_cChar):
        XS_iValue = 0
        if XS_cChar.isalpha():
            XS_iValue = (ord(XS_cChar.upper()) - 65) % 9 + 1
        return XS_iValue

    # PRIVATE: reduces until one digit is left
    # keeps looping while total has 2 or more digits
    # % 10 is the last digit, // 10 is the rest. Example: 27 = 7 + 2 = 9
    def __reduceNumber(self, XS_iNumber):
        while XS_iNumber > 9:
            XS_iNumber = (XS_iNumber % 10) + (XS_iNumber // 10)
        return XS_iNumber

    # returns name and DoB
    def getName(self):
        return self.__XS_sName
    def getBirthdate(self):
        return self.__XS_sDOB

    # returns the six numerology numbers
    def getLifePath(self):
        return self.__XS_iLifePath

    def getBirthDay(self):
        return self.__XS_iBirthDay

    def getAttitude(self):
        return self.__XS_iAttitude

    def getSoul(self):
        return self.__XS_iSoul

    def getPersonality(self):
        return self.__XS_iPersonality

    def getPowerName(self):
        return self.__XS_iPowerName
