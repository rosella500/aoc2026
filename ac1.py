with open("ac1.txt", "r") as file:
    partDict = {}
    for line in file:
        partNum = int(line)
        if partNum in partDict:
            partDict[partNum] = partDict[partNum] + 1
        else:
            partDict[partNum] = 1
    
    sortedTuples = sorted(partDict.items(), key=lambda item: item[1], reverse=False)
    topThree = sortedTuples[:3]
    print("Top 3 mult: "+str(topThree[0][0] * topThree[1][0] * topThree[2][0]))