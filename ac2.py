def get_distance(origin, dest):
    waypoints = "roygbv"
    originIndex = waypoints.index(origin)
    destIndex = waypoints.index(dest)
    if destIndex <= originIndex:
        destIndex += len(waypoints)
    return destIndex - originIndex

with open("ac2.txt", "r") as file:
    waypointDict = {'r':0, 'v': 0, 'b':0, 'g':0, 'y':0, 'o':0}
    for waypoint in file.readline():
        waypointDict[waypoint] = waypointDict[waypoint] + 1
        
    print(waypointDict)
    origin = "r"
    distance = 0
    for waypoint in waypointDict.items():
        for x in range(waypoint[1]):
            dest = waypoint[0];
            distance += get_distance(origin, dest)
            origin = dest
        
        
    print("Total distance traveled: "+str(distance))
    
    
