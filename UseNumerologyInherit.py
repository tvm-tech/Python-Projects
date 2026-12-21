from datetime import datetime
from NumerologyLifePathDetails import NumerologyLifePathDetails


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

    if sDOBTVM[2] == "-":
        sDateFormatTVM = "%m-%d-%Y"
    else:
        sDateFormatTVM = "%m/%d/%Y"

    try:
        datetime.strptime(sDOBTVM, sDateFormatTVM)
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
        sDOBTVM = input(
            "Enter the client's birth date (mm-dd-yyyy or mm/dd/yyyy): "
        )

        if isValidDate(sDOBTVM) == False:
            print("Enter a valid date in mm-dd-yyyy or mm/dd/yyyy format.")

    oNumerologyTVM = NumerologyLifePathDetails(sNameTVM, sDOBTVM)

    print(f"Client Name: {oNumerologyTVM.Name.upper()}")
    print(f"Client DOB: {oNumerologyTVM.Birthdate}")
    print(f"Life Path: {oNumerologyTVM.LifePath}")
    print(f"Life Path Description: {oNumerologyTVM.LifePathDescription}")
    print(f"Attitude: {oNumerologyTVM.Attitude}")
    print(f"Birthday: {oNumerologyTVM.Birthday}")
    print(f"Personality: {oNumerologyTVM.Personality}")
    print(f"Power Name: {oNumerologyTVM.PowerName}")
    print(f"Soul: {oNumerologyTVM.Soul}")


main()