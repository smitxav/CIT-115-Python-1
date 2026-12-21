#Name: Xavier Smit

#Code Assignment: Interplanetary Weights Dictionaries
#I liked how my past results could be saved and displayed back
#I struggled with the nested dictionary at first, as it needed two
#lookups like dictPlanetHistory[name][planet] to get one weight
#I liked using dictionaries more than lists for this assignment,
# as you can look things up by name instead of position.
#Pickling is a neat way of keeping data between program runs
#I learned how to use .lower() to make the name check work
#no matter how it was capitalized.
#I learned that dictionaries can hold other
#dictionaries, which is useful for storing related data

import pickle


#Loads past results, shows them if asked, gets new weights, then saves everything
def main():
    sFileNameXS = "xsPlanetaryWeights.db"  # pickle file named with my initials

    #surface gravity factor for each planet (key: planet, value: factor)
    dictPlanetFactorsXS = {}
    dictPlanetFactorsXS["Mercury"] = 0.38
    dictPlanetFactorsXS["Venus"] = 0.91
    dictPlanetFactorsXS["Moon"] = 0.165
    dictPlanetFactorsXS["Mars"] = 0.38
    dictPlanetFactorsXS["Jupiter"] = 2.34
    dictPlanetFactorsXS["Saturn"] = 0.93
    dictPlanetFactorsXS["Uranus"] = 0.92
    dictPlanetFactorsXS["Neptune"] = 1.12
    dictPlanetFactorsXS["Pluto"] = 0.066

    #load past results from the pickle file ("rb" = read binary)
    dictPlanetHistory = {}
    try:
        with open(sFileNameXS, "rb") as fileInXS:
            dictPlanetHistory = pickle.load(fileInXS)
        print(f"Loaded history for {len(dictPlanetHistory)} people.")
    #the file won't exist on the first run
    except FileNotFoundError:
        print(f"{sFileNameXS} not listed. A new history will be created.")

    #keep asking until Y, y, N or n is entered
    sSeeHistoryXS = ""
    while sSeeHistoryXS not in ("Y", "y", "N", "n"):
        sSeeHistoryXS = input("See previous history? Enter Y or N: ").strip()  # strip removes spaces

    if sSeeHistoryXS == "Y" or sSeeHistoryXS == "y":
        iCountXS = 0
        for sPastNameXS in dictPlanetHistory:
            iCountXS = iCountXS + 1
            print(f"\n#{iCountXS} {sPastNameXS}, here are your weights on our Solar System's planets:")
            # each persons value is their own dictionary of planet weights
            for sPlanetXS in dictPlanetHistory[sPastNameXS]:
                fPastWeightXS = dictPlanetHistory[sPastNameXS][sPlanetXS]
                print(f"Weight on {sPlanetXS + ':':<10}{fPastWeightXS:10.2f}")  #Alignment for output readability

        #a count of 0 means the history is empty
        if iCountXS == 0:
            print("No history to show.")
        print()

    #lowercase copies of used names so the check ignores capitalization
    listUsedNamesXS = [sKeyXS.lower() for sKeyXS in dictPlanetHistory]
    bKeepGoingXS = True
    while bKeepGoingXS:
        sNameXS = input("Enter a unique name (or press Enter to quit): ").strip()
        #a blank name ends the loop
        if sNameXS == "":
            bKeepGoingXS = False
        elif sNameXS.lower() in listUsedNamesXS:
            print(f"Sorry, {sNameXS} is taken. Please choose another name.")
        else:
            #keep asking until a valid number is entered
            bValidXS = False
            fWeightEnteredXS = 0.0
            while not bValidXS:
                try:
                    fWeightEnteredXS = float(input("Enter your Earth weight in Lbs: "))
                    bValidXS = True
                except ValueError:
                    print("Please enter a number such as 70.5")

            #calculate, store and print the weight on each planet
            dictPersonWeights = {}
            print(f"\n{sNameXS}, here are your weights on our Solar System's planets:")
            for sPlanetXS, fFactorXS in dictPlanetFactorsXS.items():
                fPlanetWeightXS = fWeightEnteredXS * fFactorXS
                dictPersonWeights[sPlanetXS] = fPlanetWeightXS
                print(f"Weight on {sPlanetXS + ':':<10}{fPlanetWeightXS:10.2f}")  #Alignment for output
            print()

            #save the person to history and mark the name as used
            dictPlanetHistory[sNameXS] = dictPersonWeights
            listUsedNamesXS.append(sNameXS.lower())

    #write the updated history back to the pickle file ("wb" = write binary)
    with open(sFileNameXS, "wb") as fileOutXS:
        pickle.dump(dictPlanetHistory, fileOutXS)
    print("Your results have been saved.")


main()