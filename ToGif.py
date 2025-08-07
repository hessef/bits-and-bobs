# -*- coding: utf-8 -*-
"""
Created on Wed Jul 30 09:29:48 2025

@author: frederick.hesse
"""

import os
import imageio
import sys

def Save(fname="Sobel360.gif"):
    imges = []
    
    directory_path = "./Gif"
    
    for filename in os.listdir(directory_path):
        filepath = os.path.join(directory_path, filename)
        if os.path.isfile(filepath):
            imges.append(imageio.imread(filepath))
    imageio.mimsave(f'./TestOutputs/{fname}.gif', imges, format='GIF', fps=60)

def ChangeFPS(fname):
    directory_path = "./TestOutputs"

    file_path = os.path.join(directory_path,fname)

    source = imageio.mimread(file_path)

    imageio.mimsave(file_path, source, format='GIF', fps=60)

def main():
    Save()
if __name__ == '__main__':
    if main():
        sys.exit(0)
    else:
        sys.exit(1)