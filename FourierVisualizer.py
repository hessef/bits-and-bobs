# ==================================================================
# Ported from MATLAB code to matplotlib
# Original MATLAB code is not mine and can be
# found at the link below:
# https://www.mathworks.com/matlabcentral/fileexchange/49533-fourier-series-animation-using-harmonic-circles
# ==================================================================

#region IMPORTS
import matplotlib.pyplot as plt
from matplotlib.patches import ConnectionPatch
import numpy as np
from numpy import cos, sin
import sys, os
import ToGif #to save gifs
from tqdm import tqdm #for progress bars
#endregion

#region RENAMING VALUES
pi = np.pi
#endregion

#region SET CONTROL VARIABLES
dumpVid = True  #whther to write video to file
Lw      = 2     #line width
Fs      = 12    #font size
#endregion

#region SIGNAL
num_points  = 220 #number of spatial points
dx          = (2*pi)/num_points #discretization size
x           = np.arange(0, (6*pi)+dx, dx) # utilized x range

#Individual Harmonics
A=4
f1sin = (A*sin(x)/pi)
f1cos = (A*cos(x)/pi)
f2sin = (A*sin(3*x)/(3*pi))
f2cos = (A*cos(3*x)/(3*pi))
f3sin = (A*sin(5*x)/(5*pi))
f3cos = (A*cos(5*x)/(5*pi))
f4sin = (A*sin(7*x)/(7*pi))
f4cos = (A*cos(7*x)/(7*pi))
f5sin = (A*sin(9*x)/(9*pi))
f5cos = (A*cos(9*x)/(9*pi))


#(square wave to be synthesized)
f = f1sin + f2sin + f3sin + f4sin
#endregion

#region CIRCLES
Nt          = 100       #number of points over the circles
dtheta      = (2*pi)/Nt #discretization over circles
theta       = np.arange(0,(2*pi)+dtheta, dtheta)      #span the whole 2pi

#Circle points
x1 = (A/pi)*cos(theta)
y1 = (A/pi)*sin(theta)
x2 = (A/(3*pi))*cos(3*theta)
y2 = (A/(3*pi))*sin(3*theta)
x3 = (A/(5*pi))*cos(5*theta)
y3 = (A/(5*pi))*sin(5*theta)
x4 = (A/(7*pi))*cos(7*theta)
y4 = (A/(7*pi))*sin(7*theta)
#endregion

#region PART 1
def Part1():
    print("=====RENDERING HARMONIC CIRCLES=====")
    fig = plt.figure(figsize=(10, 5))
    fig.clf()
    fig.savefig
    ax1 = fig.add_subplot(1, 2, 1)
    ax2 = fig.add_subplot(1, 2, 2)

    plt.ion()
    
    # Animation loop
    for i in tqdm(range(len(x))):
        #region HARMONIC 1
        # Subplot 1: Circle
        ax1.clear()
        ax1.plot(x1, y1, linewidth=Lw, color='b')
        ax1.plot([0, f1cos[i]], [0, f1sin[i]], color='b', linewidth=Lw)
        ax1.plot(f1cos[i], f1sin[i], 'bo', markersize=8)
        ax1.set_xlim([-2.5, 2.5])
        ax1.set_ylim([-2.5, 2.5])
        ax1.set_aspect('equal')
        ax1.grid(True)
        ax1.set_title('Circle Representation')

        # Subplot 2: Signal
        ax2.clear()
        ax2.plot(x[:i+1], f1sin[:i+1], linewidth=Lw, color='b')
        ax2.plot(x[i], f1sin[i], 'bo', markersize=8)
        ax2.set_xlim([0, 19])
        ax2.set_ylim([-2.5, 2.5])
        ax2.grid(True)
        ax2.set_title('Signal')

        # Create annotation (dotted line from circle to signal)
        con1 = ConnectionPatch(
            xyA=(f1cos[i], f1sin[i]), coordsA=ax1.transData,
            xyB=(x[i], f1sin[i]), coordsB=ax2.transData,
            arrowstyle='-', color='b', linewidth=Lw
        )
        fig.add_artist(con1)
        #endregion

        #region HARMONIC 2
        # Subplot 1: Circle
        ax1.plot(x2, y2, linewidth=Lw, color='r')
        ax1.plot([0, f2cos[i]], [0, f2sin[i]], color='r', linewidth=Lw)
        ax1.plot(f2cos[i], f2sin[i], 'ro', markersize=8)

        # Subplot 2: Signal
        ax2.plot(x[:i+1], f2sin[:i+1], linewidth=Lw, color='r')
        ax2.plot(x[i], f2sin[i], 'ro', markersize=8)

        # Create annotation (dotted line from circle to signal)
        con2 = ConnectionPatch(
            xyA=(f2cos[i], f2sin[i]), coordsA=ax1.transData,
            xyB=(x[i], f2sin[i]), coordsB=ax2.transData,
            arrowstyle='-', color='r', linewidth=Lw
        )
        fig.add_artist(con2)
        #endregion

        #region HARMONIC 3
        # Subplot 1: Circle
        ax1.plot(x3, y3, linewidth=Lw, color='g')
        ax1.plot([0, f3cos[i]], [0, f3sin[i]], color='g', linewidth=Lw)
        ax1.plot(f3cos[i], f3sin[i], 'go', markersize=8)

        # Subplot 2: Signal
        ax2.plot(x[:i+1], f3sin[:i+1], linewidth=Lw, color='g')
        ax2.plot(x[i], f3sin[i], 'go', markersize=8)

        # Create annotation (dotted line from circle to signal)
        con3 = ConnectionPatch(
            xyA=(f3cos[i], f3sin[i]), coordsA=ax1.transData,
            xyB=(x[i], f3sin[i]), coordsB=ax2.transData,
            arrowstyle='-', color='g', linewidth=Lw
        )
        fig.add_artist(con3)
        #endregion

        plt.tight_layout()
        if dumpVid == True:
            if i < 10:
                fname = f"00{i}"
            elif i < 100:
                fname = f"0{i}"
            else:
                fname = str(i)
            fig.savefig(f'./Gif/HarmonicCircles{fname}.jpg')
        plt.pause(0.01)  # pause to show animation effect
        con1.remove()
        con2.remove()
        con3.remove()
        
    plt.ioff()
    plt.close()
    if dumpVid == True:
        print(f"\n=====SAVING ANIMATION HARMONIC CIRCLES AS GIF=====\n")
        ToGif.Save("HarmonicCircles")
        print("=====CLEANING UP TEMP JPG FILES=====")
        for file_name in tqdm(os.listdir("./Gif")):
            file_path = os.path.join("./Gif", file_name)
            if os.path.isfile(file_path):
                os.remove(file_path)
    return True
#endregion

#region PART 2
def Part2():
    print("\n=====RENDERING HARMONIC SUM=====")
    fig = plt.figure(figsize=(10, 5))
    fig.clf()
    ax1 = fig.add_subplot(1, 2, 1)
    ax2 = fig.add_subplot(1, 2, 2)
    plt.ion()

    for i in tqdm(range(len(x))):
        ax1.clear()
        #region HARMONIC 1
        #draw subplot 1
        ax1.plot(x1, y1, linewidth=Lw, color='b') #draw circle
        ax1.plot([0, f1cos[i]], [0, f1sin[i]], color='b', linewidth=Lw) #draw line from center to edge
        ax1.plot(f1cos[i], f1sin[i], 'bo', markersize=8) #add marker at current location along edge
        #set the size of the graph
        ax1.set_xlim([-2.5, 2.5])
        ax1.set_ylim([-2.5, 2.5])
        ax1.set_aspect('equal')
        ax1.grid(True) #enable grid lines
        ax1.set_title('Harmonic Circles')
        #set coordinates for the center of the next circle
        [xf1,yf1] = f1cos[i], f1sin[i]
        #endregion

        #region HARMONIC 2
        #draw subplot 2
        ax1.plot(x2+f1cos[i], y2+f1sin[i], linewidth=Lw, color='r') #draw circle
        ax1.plot([f1cos[i]+[0, f2cos[i]]], [f1sin[i]+[0, f2sin[i]]], color='r', linewidth=Lw) #draw line from center to edge
        ax1.plot(f1cos[i]+f2cos[i], f1sin[i]+f2sin[i], 'ro', markersize=8) #add marker at current location along edge
        #set coordinates for the center of the next circle
        [xf2,yf2] = f1cos[i]+f2cos[i], f1sin[i]+f2sin[i]
        #endregion

        #region HARMONIC 3
        #draw subplot 3
        ax1.plot(x3+f1cos[i]+f2cos[i], y3+f1sin[i]+f2sin[i], linewidth=Lw, color='g') #draw circle
        ax1.plot([f1cos[i]+f2cos[i]+[0, f3cos[i]]], [f1sin[i]+f2sin[i]+[0, f3sin[i]]], color='g', linewidth=Lw) #draw line from center to edge
        ax1.plot(f1cos[i]+f2cos[i]+f3cos[i], f1sin[i]+f2sin[i]+f3sin[i], 'go', markersize=8) #add marker at current location along edge
        #set coordinates for the center of the next circle
        [xf3,yf3] = f1cos[i]+f2cos[i]+f3cos[i], f1sin[i]+f2sin[i]+f3sin[i]
        #endregion

        #region HARMONIC 4
        #draw subplot 4
        ax1.plot(x4+f1cos[i]+f2cos[i]+f3cos[i], y4+f1sin[i]+f2sin[i]+f3sin[i], linewidth=Lw, color='k') #draw circle
        ax1.plot([f1cos[i]+f2cos[i]+f3cos[i]+[0, f4cos[i]]], [f1sin[i]+f2sin[i]+f3sin[i]+[0, f4sin[i]]], color='k', linewidth=Lw) #draw line from center to edge
        ax1.plot(f1cos[i]+f2cos[i]+f3cos[i]+f4cos[i], f1sin[i]+f2sin[i]+f3sin[i]+f4sin[i], 'ko', markersize=8) #add marker at current location along edge
        #set coordinates for the center of the next circle
        [xf4,yf4] = f1cos[i]+f2cos[i]+f3cos[i]+f4cos[i], f1sin[i]+f2sin[i]+f3sin[i]+f4sin[i]
        #endregion

        #region RESULTING SIGNAL
        ax2.clear()
        ax2.set_xlim([0, 19])
        ax2.set_ylim([-2.5, 2.5])
        ax2.grid(True)
        ax2.set_title('Signal')
        ax2.plot(x[:i+1], f[:i+1], linewidth=Lw, color='m')
        ax2.plot(x[i], f[i], 'mo', markersize=8)
        #endresult

        #region CONNECTING LINE
        con = ConnectionPatch(
            xyA=(xf4, yf4), coordsA=ax1.transData,
            xyB=(x[i], f[i]), coordsB=ax2.transData,
            arrowstyle='-', color='m', linewidth=Lw
        )
        fig.add_artist(con)
        #endresult

        plt.tight_layout()
        if dumpVid == True:
            if i < 10:
                fname = f"00{i}"
            elif i < 100:
                fname = f"0{i}"
            else:
                fname = str(i)
            fig.savefig(f'./Gif/HarmonicSummation{fname}.jpg')
        plt.pause(0.01)  # pause to show animation effect
        con.remove()
    
    plt.ioff()
    plt.close()
    if dumpVid == True:
        print(f"\n=====SAVING ANIMATION HARMONIC SUMMATION AS GIF=====\n")
        ToGif.Save("HarmonicSummation")
        print("=====CLEANING UP TEMP JPG FILES=====")
        for file_name in tqdm(os.listdir("./Gif")):
            file_path = os.path.join("./Gif", file_name)
            if os.path.isfile(file_path):
                os.remove(file_path)
#endregion

def main():
    Part1()
    Part2()

if __name__ == '__main__':
    if main():
        sys.exit(0)
    else:
        sys.exit(1)