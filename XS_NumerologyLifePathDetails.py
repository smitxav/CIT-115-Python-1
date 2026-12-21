# Name: Xavier Smit
# Assignment: Numerology Inheritance
# child class that inherits from Numerology
# turns the 'get' methods into properties and adds a Life Path description
# brings in the parent class (keep files in same directory)

from XS_Numerology import Numerology

# inherits everything from Numerology
class NumerologyLifePathDetails(Numerology):

    # Private: Life Path number matched to its description
    __XS_DESCRIPTIONS = {
        1: "The Independent; Wants to work/think for themselves",
        2: "The Mediator; Avoids conflict and wants love and harmony",
        3: "The Performer; Likes music, art and to perform or get attention",
        4: "The Teacher/Truth Seeker; Is meant to be a teacher or mentor and is truthful",
        5: "The Adventurer; Likes to travel and meet others, often a extrovert",
        6: "The Inner Child; Is meant to be a parent and/or one that is young at heart",
        7: "The Naturalist; Enjoy nature and water and alternative life paths, open to spirituality",
        8: "The Executive; Gravitates to money and power",
        9: "The Humanitarian; Helps others and/or experiences pain and learns the hard way",
    }

    # calls the parent's __init__ with super() to calculate the numbers
    def __init__(self, XS_sName, XS_sDOB):
        super().__init__(XS_sName, XS_sDOB)

    # properties return the parent numbers. Example: XS_oPerson.Soul
    @property
    def Name(self):
        return self.getName()

    @property
    def Birthdate(self):
        return self.getBirthdate()

    @property
    def Attitude(self):
        return self.getAttitude()

    @property
    def BirthDay(self):
        return self.getBirthDay()

    @property
    def LifePath(self):
        return self.getLifePath()

    @property
    def Personality(self):
        return self.getPersonality()

    @property
    def PowerName(self):
        return self.getPowerName()

    @property
    def Soul(self):
        return self.getSoul()

    # returns the description for the Life Path numer
    def getLifePathDescription(self):
        # uses getLifePath() from the parent as the key, 'Unknown' if not found
        return self.__XS_DESCRIPTIONS.get(self.getLifePath(), "Unknown Life Path")

    # Life Path description as a property
    @property
    def LifePathDescription(self):
        return self.getLifePathDescription()
