"""
Main file for video-to-MP3 converter
------------------------------------
Author: Ace Carpenter

"""
#Import modules
from MP3_Downloader import download_audio
from MP3_Downloader import download_audio_from_CSV_origin
from CSV_Reader import csv_reader
from Video_Finder import find_song

#Import packages used for file path selection
import tkinter as tk
from tkinter import filedialog

"""
Prompts the user for a URL or CSV as well as a MP3 file path and calls coresponding modules

>If user has URL, will call modules MP3_Downloader.py

>If user has CSV, will call modules CSV_Reader.py, Video_Finder.py, and MP3_Downloader.py
"""

#For testing, the Playlist URL to use is: https://music.youtube.com/playlist?list=PLX26q88pIDiw


def main():
    #Prompts user to make a choice in downloading method (CSV or Youtube music playlist URL)
    user_choice = input(f"Hello! Welcome to the Video-to-MP3 Converter.\n"
                        + '~'*40
                        +"\nDo you have a YouTube playlist URL (1) or a CSV (2)\nChoose: (1, 2) ")
    #Loops until either 1 or 2 is selected
    while user_choice != "1" and user_choice != "2":
        print("Try again buddy.")
        user_choice = input(f"Do you have a YouTube playlist URL (1) or a CSV (2)\nChoose: (1, 2) ")
    #Prompts user for URL
    if user_choice == "1":
        URL_input = input("Paste URL here: ")
        #Setting up path the converted MP3('s) will be stored
        print("Select where you want you MP3 Files to be stored")
        MP3_file_path = filedialog.askdirectory(title = "Select where you want you MP3 Files to be stored")
        #Call video downloading function from MP3_Downloader.py
        download_audio(URL_input, MP3_file_path)
        print("Done!")

    else:
        #Prompts user for path where CSV is stored
        print("Select CSV File")
        CSV_file_path = filedialog.askopenfilename(title = "Select CSV File", filetypes=[("CSV Files," "*.csv")])
        #Setting up path the converted MP3('s) will be stored
        print("Select where you want you MP3 Files to be stored")
        MP3_file_path = filedialog.askdirectory(title = "Select where you want you MP3 Files to be stored")
        #Convert CVS into readable list of dictionaries (rows)
        CSV_df = csv_reader(CSV_file_path)
        #Search Youtube music by looping through CSV list
        song_ids = find_song(CSV_df)
        #Use found song_ids to configure a URL and download audio
        download_audio_from_CSV_origin(song_ids, MP3_file_path)
        
        print("Done!")


if __name__ == "__main__":
    main()