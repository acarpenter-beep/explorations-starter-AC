"""
Video_Finder file for video-to-MP3 converter
------------------------------------
Author: Ace Carpenter

"""

#Import function used to find songs on Youtube
#(First needed to installed ytmusicapi to Thonny by finding it in tools)
from ytmusicapi import YTMusic

#Import the read CSV function (df is the csv-to-dataframe returned by read_CSV function)
from CSV_Reader import csv_reader

"""
Video_Finder uses the readable list of dictionaries created by CSV_Reader to search for each song on YouTube Music and stores the video's accociated song_id

"""

song_ids =[]

df = [{'Track Name': 'Dream a Little Dream of Me', 'Artist Name(s)': 'Ozzie Nelson', 'Album Name': 'Dream a Little Dream of Me', 'Album Release Date': 1930}, {'Track Name': 'Take Me Out To The Ball Game', 'Artist Name(s)': 'Albert Von Tilzer, w. Jack Norworth', 'Album Name': 'Chicago Sport Hits', 'Album Release Date': 1908}, {'Track Name': 'Yes! We Have No Bananas', 'Artist Name(s)': 'Frank Silver and Billy Jones', 'Album Name': 'Hits of the 1920s Origional Recordings', 'Album Release Date': 1896}, {'Track Name': 'Beale Street Blues', 'Artist Name(s)': 'W.C. Handy and Luther Henderson', 'Album Name': 'The Essential Canadian Brass', 'Album Release Date': 1917}, {'Track Name': "It's a Long Way to Tipperary - 1914", 'Artist Name(s)': 'John McCormack', 'Album Name': "Oh! It's a Lovley War", 'Album Release Date': 1914}]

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