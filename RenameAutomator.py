# ============================================================
# This code runs through all the episodes of a TV show and
# renames the files for Plex
# ============================================================

import os
import sys

def GetSeasons():
    """
    This function gets all the seasons (as folders containing episodes) and returns them
    """
    seasons = [item.path for item in os.scandir(os.path.join('.')) if item.is_dir()]
    return seasons

def RenameEpisodes(season, season_number):
    """
    This function renames all episodes in a season (as video files) to match the sxxexx naming scheme
    
    :param season: The season's directory
    :param season_number: The current season's number

    :type season: path
    :type season_number: int
    """

    #add a 0 to the season number if it is less than 10
    if season_number < 10:
        sxx = f'0{season_number}'
    else:
        sxx = f'{season_number}'

    episodes = os.listdir(os.path.join(season))

    counter = 1 #episode counter
    for episode in episodes:
        current_filename = episode
        
        #the last 4 characters will always be the file extension
        file_extension = episode[-4:]
        
        #add a 0 to the episode number if it is less than 10
        if counter < 10:
            exx = f'0{counter}'
        else:
            exx = f'{counter}'
        
        counter += 1
        
        #create the new filename and print it to the terminal
        new_filename = f"s{sxx}e{exx}{file_extension}"
        print(f"OLD FILENAME: {current_filename}")
        print(f"NEW FILENAME: {new_filename}\n")

        #rename the file in windows
        os.rename(os.path.join(season, current_filename), os.path.join(season, new_filename))

def main():
    seasons = GetSeasons()

    counter = 1
    for season in seasons:
        RenameEpisodes(season, counter)
        counter += 1

if __name__ == '__main__':
    if main():
        sys.exit(0)
    else:
        sys.exit(1)