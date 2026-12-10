"""
MP3_Downloader file for video-to-MP3 converter
------------------------------------
Author: Ace Carpenter

"""
#Import function used to download Youtube music playlists
#(First needed to installed yt_dlp to Thonny by finding it in tools)
import yt_dlp

"""
Downloads the audio from a Youtube playlist/video, converts it to MP3 file format,
and embeds the video metadata (song title, album name, artist name, and cover art)

"""

#Test URL and MP3 file path location to mimic user input
test_url = ['https://music.youtube.com/playlist?list=PLX26q88pIDiw']
test_song_id = ['tIHjS1C_--E', 'GAxWCDvzHY0', 'dOrGCdUsFfM', 'jWQhageiMrs', 'akXVvCk5v0g']
test_file_path = "C:/Users/acecc/OneDrive/Documents/CSC110/MP3_Storage"
test_CSV_df = [{'Track Name': 'Dream a Little Dream of Me', 'Artist Name(s)': 'Ozzie Nelson', 'Album Name': 'Dream a Little Dream of Me', 'Album Release Date': 1930}, {'Track Name': 'Take Me Out To The Ball Game', 'Artist Name(s)': 'Albert Von Tilzer, w. Jack Norworth', 'Album Name': 'Chicago Sport Hits', 'Album Release Date': 1908}, {'Track Name': 'Yes! We Have No Bananas', 'Artist Name(s)': 'Frank Silver and Billy Jones', 'Album Name': 'Hits of the 1920s Origional Recordings', 'Album Release Date': 1896}, {'Track Name': 'Beale Street Blues', 'Artist Name(s)': 'W.C. Handy and Luther Henderson', 'Album Name': 'The Essential Canadian Brass', 'Album Release Date': 1917}, {'Track Name': "It's a Long Way to Tipperary - 1914", 'Artist Name(s)': 'John McCormack', 'Album Name': "Oh! It's a Lovley War", 'Album Release Date': 1914}]

def download_audio_URL(URL, MP3_file_path):
    URL = URL.replace('music.youtube.com', 'www.youtube.com')
    #Configure desired yt_dlp settings as a list containing a dictionary using help page https://man.archlinux.org/man/yt-dlp.1
    ydl_opts = {'format' : 'mp3/bestaudio/best',
                'outtmpl' : MP3_file_path + '/%(title)s.%(ext)s',
                #Tells ydl_opts where my ffmeg package is installed
                    #(I had to download the FFmpeg program using windows version of https://www.gyan.dev/ffmpeg/builds/)
                'ffmpeg_location' : r"C:\Users\acecc\OneDrive\Documents\CSC110\ffmpeg-2026-11-26-git-17de9f8597-essentials_build\bin",
                #Adds the youtube thumbnail as cover art
                'writethumbnail': True,
                'embedthumbnail': True,
                
    'postprocessors': [{
        'key' : 'FFmpegExtractAudio',
        'preferredcodec': 'mp3'
        },
        {'key' : 'FFmpegThumbnailsConvertor',
         'format': 'jpg'},
        {'key' : 'EmbedThumbnail',
         'already_have_thumbnail' : False},
        {'key': 'FFmpegMetadata'
         }
                       ]
                }
    #Call to download audio from videos
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        error_code = ydl.download(URL)



def download_audio_CSV(song_ids, test_file_path, CSV_df):
    #Get metadata

    #Configure desired yt_dlp settings as a list containing a dictionary using help page https://man.archlinux.org/man/yt-dlp.1
    ydl_opts = {'format' : 'mp3/bestaudio/best',
                'outtmpl' : test_file_path + '/%(title)s.%(ext)s',
                #Tells ydl_opts where my ffmeg package is installed
                    #(I had to download the FFmpeg program using windows version of https://www.gyan.dev/ffmpeg/builds/)
                'ffmpeg_location' : r"C:\Users\acecc\OneDrive\Documents\CSC110\ffmpeg-2026-11-26-git-17de9f8597-essentials_build\bin",
                #Adds the youtube thumbnail as cover art
                'writethumbnail': True,
                'embedthumbnail': True,
                
    'postprocessors': [{
        'key' : 'FFmpegExtractAudio',
        'preferredcodec': 'mp3'
        },
        {'key' : 'FFmpegThumbnailsConvertor',
         'format': 'jpg'},
        {'key' : 'EmbedThumbnail',
         'already_have_thumbnail' : False},
        {'key': 'FFmpegMetadata'
         }
                       ]
                }
    
    
    #Call to download audio from videos
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        for i in range(len(song_ids)):
            
            #Get CSV metadata
            track_name = CSV_df[i]['Track Name']
            artist = CSV_df[i]['Artist Name(s)']
            album = CSV_df[i]['Album Name']
            year = CSV_df[i]['Album Release Date']
            
            #Convert video Ids into individual URLS
            song_url = ["https://www.youtube.com/watch?v=" + song_ids[i]]
            
            #Get Youtube metadata
            info = ydl.extract_info(song_url[0], download = False)
            
            #Replace Youtube metadata with CSV metadata
            info['title'] = track_name
            info['artist'] = artist
            info['album'] = album
            info['release_year'] = str(year)
            
            #Downloads audio
            error_code = ydl.process_ie_result(info, download=True)