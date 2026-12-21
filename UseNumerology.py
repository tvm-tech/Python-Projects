from datetime import datetime
from Numerology import Numerology


def isValidDate(sDOBTVM):
    if len(sDOBTVM) != 10:
        return False

    if sDOBTVM[2] not in "-/":
        return False

    if sDOBTVM[5] != sDOBTVM[2]:
        return False

    for iPositionTVM in range(len(sDOBTVM)):
        if iPositionTVM != 2 and iPositionTVM != 5:
            if sDOBTVM[iPositionTVM] < "0" or sDOBTVM[iPositionTVM] > "9":
                return False

    try:
        if sDOBTVM[2] == "-":
            datetime.strptime(sDOBTVM, "%m-%d-%Y")
        else:
            datetime.strptime(sDOBTVM, "%m/%d/%Y")
    except ValueError:
        return False

    return True


def main():
    sNameTVM = ""

    while sNameTVM == "":
        sNameTVM = input("Enter the client's full name: ").strip()

        if sNameTVM == "":
            print("Name cannot be blank.")

    sDOBTVM = ""

    while isValidDate(sDOBTVM) == False:
        sDOBTVM = input("Enter the client's birth date (mm-dd-yyyy or mm/dd/yyyy): ")

        if isValidDate(sDOBTVM) == False:
            print("Enter a valid date in mm-dd-yyyy or mm/dd/yyyy format.")

    oNumerologyTVM = Numerology(sNameTVM, sDOBTVM)

    print(f"Client Name: {oNumerologyTVM.getName().upper()}")
    print(f"Client DOB: {oNumerologyTVM.getBirthdate()}")
    print(f"Life Path: {oNumerologyTVM.getLifePath()}")
    print(f"Attitude: {oNumerologyTVM.getAttitude()}")
    print(f"Birthday: {oNumerologyTVM.getBirthDay()}")
    print(f"Personality: {oNumerologyTVM.getPersonality()}")
    print(f"Power Name: {oNumerologyTVM.getPowerName()}")
    print(f"Soul: {oNumerologyTVM.getSoul()}")


main()