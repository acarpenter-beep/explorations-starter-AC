### Prototype I

- Currently, the video-to-MP3 converter is able to take a URL from a public YouTube music playlist and download the converted MP3 files to a specified file path.
- To accomplish this, in main the user is given two choices. If user has URL, they will be prompted to submit the URL and a MP3 file path before main calls MP3_Downloader.py to download the audio from the playlist.
- If the user has a CSV, they will be prompted for CSV and MP3 file paths, however my program can not yet read the CSV. (When it is implemented it will call the modules CSV_Reader.py, Video_Finder.py, and MP3_Downloader.py)

-I've also configured CSV_Reader.py to read a given csv and convert it into a data frame

For the next prototype, I will: 
1) Include song metadata to be downloaded in MP3_Downloader.py, such as video thumbnail image, artist name, year, and album name.
2) Create a working version of Video_Finder.py
3) Connect all modules to main since they are currently all acting separately with test URLs and file paths
