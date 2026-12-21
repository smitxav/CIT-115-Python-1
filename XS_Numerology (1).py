# Name: Xavier Smit
# Assignment: Classes and Numerology
# Reflection: i liked how the class held all the data and calculations,
# while the other program only had to call the 'get' methods.
# I struggled with __digitsToOne. it started by using recursion where the method called
# itself until one digit was left, so i changed it to a while loop that keeps adding
# until the total is 9 or less (or one digit)
# before i learned to use .isalpha() , i would have had to check each char. against the
# entire alphabet making my code longer
# in my real estate analyzer program, i could have put the reading, validation
# and calculations in a class so the main program only handles printing
# I struggled with accepting dates typed with either / or - . I solved it
# by replacing the / with a - before splitting, so both formats split into
# the same three parts and only need one check.
# takes a persons name & date of birth and calculates the
# six numerology numbers, 3 from birthdate and 3 from name

class Numerology:
# letter conversion grid, letter values from 1 to 9
    XS_VALUES = {"A": 1, "J": 1, "S": 1, "B": 2, "K": 2, "T": 2,
                  "C": 3, "L": 3, "U": 3, "D": 4, "M": 4, "V": 4,
                  "E": 5, "N": 5, "W": 5, "F": 6, "O": 6, "X": 6,
                  "G": 7, "P": 7, "Y": 7, "H": 8, "Q": 8, "Z": 8,
                  "I": 9, "R": 9}

    def __init__(self, XS_sName, XS_sDOB):
        self.XS_sName = XS_sName.upper() #save in uppercase to match grid
        self.XS_sDOB = XS_sDOB

    # PRIVATE:adds all digits and repeats until one digit is left
    # Both addition and reduction happens here
    # Example: 03/15/1962 = (0+3+1+5+1+9+6+2) = 27 = 2+7 = 9
    def __digitsToOne(self, XS_sText):
        XS_iTotal = 0
        # Step 1 (addition)
        for XS_cChar in XS_sText:
            if XS_cChar.isdigit():
                XS_iTotal += int(XS_cChar)

        # Step 2 (reduction)
        # keeps looping while total has 2 or more digits, adding to sum
        while XS_iTotal > 9:
            XS_iSum = 0
            for XS_cDigit in str(XS_iTotal):
                XS_iSum += int(XS_cDigit)
            XS_iTotal = XS_iSum
        return XS_iTotal

    # PRIVATE: adds vowels (True) or consonants (False) and reduces.
    def __addLetters(self, XS_bVowels):
        XS_iTotal = 0
        for XS_cLetter in self.XS_sName:
            if (XS_cLetter in "AEIOU") == XS_bVowels:
                XS_iTotal += self.XS_VALUES.get(XS_cLetter, 0)
        return self.__digitsToOne(str(XS_iTotal))

    # returns name and DoB
    def getName(self):
        return self.XS_sName
    def getBirthdate(self):
        return self.XS_sDOB

    # Life Path: all digits in the date.
    def getLifePath(self):
        return self.__digitsToOne(self.XS_sDOB)

    # Birth Day: digits of the day only (characters 3-4).
    def getBirthDay(self):
        return self.__digitsToOne(self.XS_sDOB[3:5])

    # Attitude: digits of month and day (first 5 characters "mm-dd").
    def getAttitude(self):
        return self.__digitsToOne(self.XS_sDOB[0:5])

    # Soul: vowel total (reduced).
    def getSoul(self):
        return self.__addLetters(True)

    # Personality: consonant total (reduced).
    def getPersonality(self):
        return self.__addLetters(False)

    # Power Name: Soul & Personality (reduced).
    def getPowerName(self):
        return self.__digitsToOne(str(self.getSoul() + self.getPersonality()))
