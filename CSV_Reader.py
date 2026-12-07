
"""
CSV_Reader file for video-to-MP3 converter
------------------------------------
Author: Ace Carpenter

"""

#Import function used to read inputed CSV
#(First needed to installed pandas to Thonny by finding it in tools)
import pandas

"""
Reads CSV inputed by user into a dataframe
"""

test_csv_file_path = r"C:\Users\acecc\OneDrive\Documents\CSC110\Final_Project\explorations-starter-AC\CSV Folder\CSC110_Playlist.csv"

#Function reads csv and converts the CSV dataframe into a list of dictionaries of each row
def csv_reader(CSV_file_path):
    df = pandas.read_csv(CSV_file_path)
    df = df.to_dict("records")
    return df
