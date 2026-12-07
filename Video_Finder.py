"""
Video_Finder file for video-to-MP3 converter
------------------------------------
Author: Ace Carpenter

"""

#Import function used to find songs on Youtube
#(First needed to installed ytmusicapi to Thonny by finding it in tools)
from ytmusicapi import YTMusic, OAuthCredentials

#Import the read CSV function (df is the csv-to-dataframe returned by read_CSV function)
from CSV_Reader import csv_reader

"""
Video_Finder uses the readable list of dictionaries created by CSV_Reader to search for each song on YouTube Music and stores the video's accociated song_id

"""
test_csv_file_path = r"C:\Users\acecc\OneDrive\Documents\CSC110\Final_Project\explorations-starter-AC\CSV Folder\CSC110_Playlist.csv"
df = csv_reader(test_csv_file_path)

song_ids =[]


def find_song(df):
    #Initializes YTMusic()
    yt = YTMusic()
    
    #Loops through every song stored in the list of dictionaries (df)
    for row in df:
    #Formatting search query 
        song_name = row["Track Name"]
        artist_name = row["Artist Name(s)"]
        year = row["Album Release Date"]
        song_query = song_name + " " + artist_name + " " + str(year)
        
    #Searching Youtube music for song
        results = yt.search(query = song_query, limit = 1)
        
    #Checks if results has at least 1 result, adds the video_id of the top song result to song_id list
        if results:
            song_ids.append(results[0]["videoId"])
        
    #If there is no results, tell user song was not found
        else:
            print("Could not find: ", song_name)
            
    return song_ids
