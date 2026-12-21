# troy mitchell
# Numerology Classes
# i liked learning how to use classes to organize code
# i struggled with understanding how to organize the calculations into methods
# i could rewrite a previous assignment using classes to organize the code into methods
# Two things I learned:
# - how to use classes to organize code
# - how to organize calculations into methods


class Numerology:
    def __init__(self, sNameTVM, sDOBTVM):
        self.sNameTVM = sNameTVM
        self.sDOBTVM = sDOBTVM

        self.dictLetterNumbersTVM = {
            "A": 1, "J": 1, "S": 1, "B": 2, "K": 2, "T": 2, "C": 3, "L": 3, "U": 3,
            "D": 4, "M": 4, "V": 4, "E": 5, "N": 5, "W": 5, "F": 6, "O": 6, "X": 6,
            "G": 7, "P": 7, "Y": 7, "H": 8, "Q": 8, "Z": 8, "I": 9, "R": 9
        }

    def getName(self):
        return self.sNameTVM

    def getBirthdate(self):
        return self.sDOBTVM

    # one digit
    def _reduceNumber(self, iNumberTVM):
        while iNumberTVM > 9:
            iTotalTVM = 0

            for sDigitTVM in str(iNumberTVM):
                iTotalTVM += int(sDigitTVM)

            iNumberTVM = iTotalTVM

        return iNumberTVM

    def getBirthDay(self):
        sDateTVM = self.sDOBTVM.replace("/", "-")
        lDatePartsTVM = sDateTVM.split("-")
        iDayTVM = int(lDatePartsTVM[1])

        return self._reduceNumber(iDayTVM)

    def getAttitude(self):
        sDateTVM = self.sDOBTVM.replace("/", "-")
        lDatePartsTVM = sDateTVM.split("-")
        iMonthTVM = int(lDatePartsTVM[0])
        iDayTVM = int(lDatePartsTVM[1])

        return self._reduceNumber(iMonthTVM + iDayTVM)

    def getLifePath(self):
        sDateNumbersTVM = self.sDOBTVM.replace("/", "").replace("-", "")
        iTotalTVM = 0

        for sDigitTVM in sDateNumbersTVM:
            iTotalTVM += int(sDigitTVM)

        return self._reduceNumber(iTotalTVM)

    # calculate both name numbers so the letter loop is only written once.
    def _getNameNumbers(self):
        iSoulTotalTVM = 0
        iPersonalityTotalTVM = 0
        sUpperNameTVM = self.sNameTVM.upper()

        for sCharacterTVM in sUpperNameTVM:
            if sCharacterTVM in self.dictLetterNumbersTVM:
                iLetterNumberTVM = self.dictLetterNumbersTVM[sCharacterTVM]

                if sCharacterTVM in "AEIOU":
                    iSoulTotalTVM += iLetterNumberTVM
                else:
                    iPersonalityTotalTVM += iLetterNumberTVM

        iSoulTVM = self._reduceNumber(iSoulTotalTVM)
        iPersonalityTVM = self._reduceNumber(iPersonalityTotalTVM)

        return iSoulTVM, iPersonalityTVM

    def getPersonality(self):
        iSoulTVM, iPersonalityTVM = self._getNameNumbers()
        return iPersonalityTVM

    def getPowerName(self):
        iSoulTVM, iPersonalityTVM = self._getNameNumbers()
        return self._reduceNumber(iSoulTVM + iPersonalityTVM)

    def getSoul(self):
        iSoulTVM, iPersonalityTVM = self._getNameNumbers()
        return iSoulTVM