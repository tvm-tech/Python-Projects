# Troy Mitchell
# i like the process of creating a handshake between files
# What I struggled with: i struggled with understanding the property decorators
# they allow for controlled access to class attributes and can add functionality to methods without changing their interface
# two things I learned:
# 1. How to use property decorators to access class attributes
# 2. How to inherit from another class and extend its functionality

from Numerology import Numerology


class NumerologyLifePathDetails(Numerology):
    def __init__(self, sNameTVM, sDOBTVM):
        super().__init__(sNameTVM, sDOBTVM)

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
    def Birthday(self):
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

    @property
    def LifePathDescription(self):
        dictDescriptionsTVM = {
            1: "The Independent: Wants to work/think for themselves",
            2: "The Mediator: Avoids conflict and wants love and harmony",
            3: "The Performer: Likes music, art and to perform or get attention",
            4: "The Teacher/Truth Seeker: Is meant to be a teacher or mentor and is truthful",
            5: "The Adventurer: Likes to travel and meet others, often an extrovert",
            6: "The Inner Child: Is meant to be a parent and/or one that is young at heart",
            7: "The Naturalist: Enjoys nature and water and alternative life paths, open to spirituality",
            8: "The Executive: Gravitate to money and power",
            9: "The Humanitarian: Helps others and/or experiences pain and learns the hard way"
        }

        return dictDescriptionsTVM[self.LifePath]