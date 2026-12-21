#Name: Xavier Smit
#Assignment: Real Estate and Files
#Reflection: i really liked actually having data to work with,
# having almost a thousand entries made the practice way more engaging, rather than
# making up numbers or info for that data.
# i struggled following how 'bValidXS' changes. it starts as true or false
# from the column count, then the price check can flip it to false. i had to
# realize one flag was carrying the result of all three checks.
# getDataInput only reads the file and returns a list of lines,
# and main does the splitting and math. i chose this so each function
# has one job. if the file ever changed, i'd only have to fix the reading
# part. a plain for loop over the file also works well for a csv, since
# every sale is already on its own line.
# 6 dictionaries used ,SUMMARY_COLUMNS, dictSummariesXS, the three totals
# dictionaries inside it ["Property Type"], ["City"] and ["Zip"]
# and dictStatsXS.
# i learned that a dictionary can keep a running total for each city, zip
# and type, so every name only shows up once, and you have to check
# if a key exists before using += on it, or the program crashes (KeyError).

# CONSTANTS
FILE_NAME = "RealEstateData.csv"
NUM_COLUMNS = 11 #expected number of fields

# summary name -> column number it is grouped by
SUMMARY_COLUMNS = {"Property Type": 7, "City": 1, "Zip": 2}
PRICE_COLUM = 8 #price is the 9th, but count starts at 0


# Attempts to read the file one line at a time into a list excluding column titles
# Error handling and returns empty list if file is missing
def getDataInput():
    listRecordsXS = []
    try:
        fileInXS = open(FILE_NAME, "r")
        # Ignore column titles, keep every line after
        bHeaderXS = True
        for sLineXS in fileInXS:
            if bHeaderXS:
                bHeaderXS = False
            else:
                listRecordsXS.append(sLineXS)
        fileInXS.close() # close file once every line is read
    # NOTE: Ensure CSV file is in same directory as program
    except FileNotFoundError:
        print(f"Error: {FILE_NAME} is missing from this folder.")
    return listRecordsXS


# Returns the median of the list as a float
def getMedian(listValuesXS):
    listValuesXS.sort() # put list in order for calculation accuracy
    iCountXS = len(listValuesXS)
    iHalfXS = iCountXS // 2
    # 0.0 default if list is empty
    fMedianXS = 0.0
    if iCountXS > 0:
        # odd= middle
        if iCountXS % 2 == 1:
            fMedianXS = listValuesXS[iHalfXS]
        # even= average both middle values
        else:
            fMedianXS = (listValuesXS[iHalfXS - 1] + listValuesXS[iHalfXS]) / 2
    return float(fMedianXS)


# Reads the sales and prints overall information & totals for each group
def main():
    listRecordsXS = getDataInput()
    listPricesXS = [] # all valid prices used in calculations
    iSkippedXS = 0 # Counts bad rows

    # one dictionary of totals for each summary for example, dictSummariesXS["City"]["Sacramento"]
    # {'property type': {}, 'city': {}, 'zip': {}}
    dictSummariesXS = {}
    for sSummaryXS in SUMMARY_COLUMNS:
        dictSummariesXS[sSummaryXS] = {}

    for sRecordXS in listRecordsXS:
        listFieldsXS = sRecordXS.strip().split(",")

        # data validation for 11 columns, a numeric price and a price above 0
        bValidXS = len(listFieldsXS) == NUM_COLUMNS
        fPriceXS = 0.0
        if bValidXS:
            try:
                fPriceXS = float(listFieldsXS[PRICE_COLUM])
                bValidXS = fPriceXS > 0
            except ValueError:
                bValidXS = False

        # if bad row, count and skip to next line. if good row, record it.
        if not bValidXS:
            iSkippedXS += 1
        else:
            listPricesXS.append(fPriceXS)
            # inner loop updates 'city', 'zip' and 'type' totals
            for sSummaryXS, iColXS in SUMMARY_COLUMNS.items():
                sKeyXS = listFieldsXS[iColXS].strip().title() #ELVERTA -> Elverta
                dictTotalsXS = dictSummariesXS[sSummaryXS]
                #add to a total or create new one
                if sKeyXS in dictTotalsXS:
                    dictTotalsXS[sKeyXS] += fPriceXS
                else:
                    dictTotalsXS[sKeyXS] = fPriceXS


    if len(listPricesXS) == 0:
        print("No valid sales data to analyze.")
    else:
        if iSkippedXS > 0:
            print(f"Skipped {iSkippedXS} invalid record(s).\n")

        # stores total in a variable for calculation
        fTotalXS = sum(listPricesXS)
        dictStatsXS = {
            "Minimum": min(listPricesXS),
            "Maximum": max(listPricesXS),
            "Sum": fTotalXS,
            "Avg": fTotalXS / len(listPricesXS),
            "Median": getMedian(listPricesXS),
        }
        # output alignment
        for sLabelXS, fValueXS in dictStatsXS.items():
            print(f"{sLabelXS:<20}{'$' + format(fValueXS, ',.2f'):>18}")

        # each summary is listed alphabetically
        for sSummaryXS, dictTotalsXS in dictSummariesXS.items():
            print(f"\nSummary by {sSummaryXS}:")
            for sKeyXS in sorted(dictTotalsXS):
                print(f"{sKeyXS:<20}{'$' + format(dictTotalsXS[sKeyXS], ',.2f'):>18}")


main()