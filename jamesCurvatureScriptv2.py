'''
 * Script that measures the curvature between 3 adjacent points in the ridge
 * Python version,
 *
 * James Bradford
 * June 2020

'''
import numpy as np
from matplotlib import pyplot as plt
import argparse

# Following two functions give us points in a circle, used for testing
def pointsInCirc(r, n=100):
    return [(r*np.cos(2*np.pi/n*x), r*np.sin(2*np.pi/n*x)) for x in range(0, n)]

def pointsInCircNeg(r, n=100):
    return [(r*np.cos(2*np.pi/n*x), -r*np.sin(2*np.pi/n*x)) for x in range(0, n)]



parser = argparse.ArgumentParser(description="Curvature script for Jaime")
parser.add_argument("-I", type=str,help="Input filename")

args = parser.parse_args()
inputFName = args.I
XYData = np.loadtxt(inputFName, delimiter="\t")


fig = plt.figure()
ax = fig.add_subplot(111)
fig.subplots_adjust(top=0.8)
ax.set_aspect('equal', adjustable='box')
ax.plot(*zip(*XYData), lw=0.8)
ax.scatter(*zip(*XYData), s=1, c="r")

# First calculate unit vectors of each subunit
# Also get the length of each sub, which we'll need later

N = len(XYData)
unitVecs = []
dS = []
for i in range(N-1):
    dX = XYData[i+1][0] - XYData[i][0]
    dY = XYData[i+1][1] - XYData[i][1]
    mag = np.sqrt(dX**2 + dY**2)
    unitVecs.append((dX/mag, dY/mag))
    dS.append(mag)

# Then calculate tangent vectors for each point
tanVecs = []
for i in range(1,N-1): # ignore endpoints
    mag = np.sqrt((unitVecs[i][0]+unitVecs[i-1][0])**2 + (unitVecs[i][1]+unitVecs[i-1][1])**2)
    tanVec = ((unitVecs[i][0]+unitVecs[i-1][0])/mag, (unitVecs[i][1]+unitVecs[i-1][1])/mag)
    tanVecs.append(tanVec)

# Then convert to angles
tanAngles = []
for i in range(N-2):
    tanAngles.append(np.arctan2(tanVecs[i][1], tanVecs[i][0]))

# Then calculate the change in angles from one to next
dAngs = []
for i in range(N-3):
    dAng = tanAngles[i+1] - tanAngles[i]
    dAng = dAng - 2*np.pi*np.floor(dAng/(2*np.pi)+0.5); # keep between 0 and 2pi
    dAngs.append(dAng)

# Then calculate the radii of curvature
Rs = []
for i in range(N-3):
    j = i+1
    if (dAngs[i] != 0): # Avoid divide by zero errors
        Rs.append(dS[j]/dAngs[i])

outputFName = "RadiusSummary.txt"
outFile = open(outputFName, "w")
outFile.write("!Radius, Curvature\n")
for i in range(len(Rs)):
    outFile.write(str(Rs[i])+", "+str(1.0/Rs[i])+"\n")
outFile.close()
plt.show()
