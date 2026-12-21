# Troy Mitchell
# Real Estate Sales Analyzer
# i liked the explicit handling of each data field
# i struggled with initially importing the CSV data correctly
# i imported the data using the getDataInput function and readlines() since it allowed me to easily read all lines from the CSV file into a list
# used 3 dictionaries
# how to calculate median, how to summarize data by different categories


def getDataInput():
    with open("RealEstateData.csv", "r") as fileDataTVM:
        lDataTVM = fileDataTVM.readlines()

    return lDataTVM


def getMedian(lPricesTVM):
    lPricesTVM.sort()
    iCountTVM = len(lPricesTVM)

    if iCountTVM % 2 == 1:
        iMiddleTVM = iCountTVM // 2
        fMedianTVM = lPricesTVM[iMiddleTVM]
    else:
        iMiddleTVM = iCountTVM // 2
        fMedianTVM = (lPricesTVM[iMiddleTVM - 1] + lPricesTVM[iMiddleTVM]) / 2

    return float(fMedianTVM)


def main():
    lDataTVM = getDataInput()
    lPricesTVM = []
    dictCityTotalsTVM = {}
    dictZipTotalsTVM = {}
    dictTypeTotalsTVM = {}

    # no top line since it contains the column headings
    for sRecordTVM in lDataTVM[1:]:
        lFieldsTVM = sRecordTVM.strip().split(",")

        sCityTVM = lFieldsTVM[1]
        sZipTVM = lFieldsTVM[2]
        sPropertyTypeTVM = lFieldsTVM[7]
        fPriceTVM = float(lFieldsTVM[8])

        lPricesTVM.append(fPriceTVM)

        if sCityTVM not in dictCityTotalsTVM:
            dictCityTotalsTVM[sCityTVM] = 0.0
        dictCityTotalsTVM[sCityTVM] = dictCityTotalsTVM[sCityTVM] + fPriceTVM

        if sZipTVM not in dictZipTotalsTVM:
            dictZipTotalsTVM[sZipTVM] = 0.0
        dictZipTotalsTVM[sZipTVM] = dictZipTotalsTVM[sZipTVM] + fPriceTVM

        if sPropertyTypeTVM not in dictTypeTotalsTVM:
            dictTypeTotalsTVM[sPropertyTypeTVM] = 0.0
        dictTypeTotalsTVM[sPropertyTypeTVM] = dictTypeTotalsTVM[sPropertyTypeTVM] + fPriceTVM

    fMinimumTVM = min(lPricesTVM)
    fMaximumTVM = max(lPricesTVM)
    fTotalTVM = sum(lPricesTVM)
    fAverageTVM = fTotalTVM / len(lPricesTVM)
    fMedianTVM = getMedian(lPricesTVM)

    print(f"{'Minimum':<12}{fMinimumTVM:>15,.2f}")
    print(f"{'Maximum':<12}{fMaximumTVM:>15,.2f}")
    print(f"{'Sum':<12}{fTotalTVM:>15,.2f}")
    print(f"{'Avg':<12}{fAverageTVM:>15,.2f}")
    print(f"{'Median':<12}{fMedianTVM:>15,.2f}")

    print()
    print("Summary by Property Type:")
    for sPropertyTypeTVM in dictTypeTotalsTVM:
        fTypeTotalTVM = dictTypeTotalsTVM[sPropertyTypeTVM]
        print(f"{sPropertyTypeTVM:<25}{fTypeTotalTVM:>15,.2f}")

    print()
    print("Summary by City:")
    for sCityTVM in dictCityTotalsTVM:
        fCityTotalTVM = dictCityTotalsTVM[sCityTVM]
        print(f"{sCityTVM.title():<25}{fCityTotalTVM:>15,.2f}")

    print()
    print("Summary by Zip:")
    for sZipTVM in dictZipTotalsTVM:
        fZipTotalTVM = dictZipTotalsTVM[sZipTVM]
        print(f"{sZipTVM:<25}{fZipTotalTVM:>15,.2f}")


main()