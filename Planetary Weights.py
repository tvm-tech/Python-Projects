# Troy Mitchell
# Planetary Weights
# i like space talk, so this is fun for me.
# i struggled with all the variables between the math instead of tangible numbers
# dictionaries and pickling are useful for storing data and retrieving it later
# i learned how to use pickle to save and load data and keep a history of user inputs

import pickle


# display stored weights 
def show_weights(sNameTVM, dictPersonWeightsTVM):
    print(f"{sNameTVM}, here are your weights on our Solar System's planets.")

    for sPlanetTVM in dictPersonWeightsTVM:
        if sPlanetTVM == "Moon":
            sLabelTVM = "Weight on our Moon:"
        else:
            sLabelTVM = f"Weight on {sPlanetTVM}:"

        fPlanetWeightTVM = dictPersonWeightsTVM[sPlanetTVM]
        print(f"{sLabelTVM:<20}{fPlanetWeightTVM:10.2f}")


def main():
    # planet names and their gravity factors
    dictGravityFactorsTVM = {
        "Mercury": 0.38,
        "Venus": 0.91,
        "Moon": 0.165,
        "Mars": 0.38,
        #"Ceres": 0.029, how dare you forget the dwarf planets!
        "Jupiter": 2.34,
        "Saturn": 0.93,
        "Uranus": 0.92,
        "Neptune": 1.12,
        "Pluto": 0.066
        #"Eris": 0.084  oh, but pluto gets all the attention!
    }

    sFileNameTVM = "TVMPlanetaryWeights.db"

    # load saved history or start a new one if it doesn't exist
    try:
        with open(sFileNameTVM, "rb") as fileHistoryTVM:
            dictPlanetHistoryTVM = pickle.load(fileHistoryTVM)
    except FileNotFoundError:
        print("No history file yet. Starting a new history.")
        dictPlanetHistoryTVM = {}

    sHistoryChoiceTVM = input("Would you like to see the history y/n: ")
    sHistoryChoiceTVM = sHistoryChoiceTVM.strip().lower()

    if sHistoryChoiceTVM == "y":
        if len(dictPlanetHistoryTVM) == 0:
            print("There is no history yet.")
        else:
            for sNameTVM in dictPlanetHistoryTVM:
                show_weights(sNameTVM, dictPlanetHistoryTVM[sNameTVM])

    while True:
        sNameTVM = input("What is your name (press Enter to quit): ")
        sNameTVM = sNameTVM.strip()

        if sNameTVM == "":
            break

        # compare casing
        bNameExistsTVM = False
        for sSavedNameTVM in dictPlanetHistoryTVM:
            if sNameTVM.lower() == sSavedNameTVM.lower():
                bNameExistsTVM = True

        if bNameExistsTVM:
            print(f"{sNameTVM} is already in the history file. Enter a unique name.")
            continue

        # ask for weight until valid
        while True:
            try:
                fEarthWeightTVM = float(input("What is your weight: "))
            except ValueError:
                print("Please enter a valid number for your weight.")
                continue
            break

        dictPersonWeightsTVM = {}

        # calculate and store each planets weight
        for sPlanetTVM in dictGravityFactorsTVM:
            fPlanetWeightTVM = fEarthWeightTVM * dictGravityFactorsTVM[sPlanetTVM]
            dictPersonWeightsTVM[sPlanetTVM] = fPlanetWeightTVM

        show_weights(sNameTVM, dictPersonWeightsTVM)
        dictPlanetHistoryTVM[sNameTVM] = dictPersonWeightsTVM

    # save history
    with open(sFileNameTVM, "wb") as fileHistoryTVM:
        pickle.dump(dictPlanetHistoryTVM, fileHistoryTVM)
main()