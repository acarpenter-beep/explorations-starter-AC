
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

#Function reads csv and (currently) prints a dataframe to help me visulize and eventually code Video_Finder.py in the future
def csv_reader():
    df = pandas.read_csv(test_csv_file_path)
    print(df)

csv_reader()


# if __name__ == "__main__":
#     main()