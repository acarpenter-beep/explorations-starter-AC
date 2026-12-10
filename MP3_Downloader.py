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

#Downloads the MP3 files when user submits URL input
def download_audio_URL(URL, MP3_file_path):
    #Configure desired yt_dlp settings as a list containing a dictionary using help page https://man.archlinux.org/man/yt-dlp.1
    ydl_opts = {'format' : 'mp3/bestaudio/best',
                'outtmpl' : MP3_file_path + '/%(title)s.%(ext)s',
                #Tells ydl_opts where my ffmeg package is installed (If my program is downloaded on a different computer, this code would need to change)
                #(I had to download the FFmpeg program using windows version of https://www.gyan.dev/ffmpeg/builds/)
                'ffmpeg_location' : r"C:\Users\acecc\OneDrive\Documents\CSC110\ffmpeg-2026-11-26-git-17de9f8597-essentials_build\bin",
                #Adds the youtube thumbnail as cover art
                'writethumbnail': True,
                'embedthumbnail': True,
                
    'postprocessors': [{
        #Tells what kind of auido file I want to make from the video
        'key' : 'FFmpegExtractAudio',
        'preferredcodec': 'mp3'
        },
        #Converts the Youtube thumbnail into a jpg, which MP3s can use
        {'key' : 'FFmpegThumbnailsConvertor',
         'format': 'jpg'},
        #Tells ydl_opts to embed the thumbnail as cover art
        {'key' : 'EmbedThumbnail',
         'already_have_thumbnail' : False},
        {'key': 'FFmpegMetadata'
         }
                       ]
                }
    #Call to download audio from videos
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        error_code = ydl.download(URL)


#Downloads the MP3 files when user submits CSV input
def download_audio_CSV(song_ids, test_file_path, CSV_df):
    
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
        #Converts the Youtube thumbnail into a jpg, which MP3s can use
        {'key' : 'FFmpegThumbnailsConvertor',
         'format': 'jpg'},
        #Tells ydl_opts to embed the thumbnail as cover art
        {'key' : 'EmbedThumbnail',
         'already_have_thumbnail' : False},
        {'key': 'FFmpegMetadata'
         }
                       ]
                }
    
    #Call to download audio from videos
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        for i in range(len(song_ids)):
            
            #Get CSV spesific metadata (Which is more accurate than the metadata from URL)
            track_name = CSV_df[i]['Track Name']
            artist = CSV_df[i]['Artist Name(s)']
            album = CSV_df[i]['Album Name']
            year = CSV_df[i]['Album Release Date']
            
            #Convert video Ids into individual URLS
            song_url = ["https://www.youtube.com/watch?v=" + song_ids[i]]
            
            #Get Youtube metadata so CSV metadata can override it
            info = ydl.extract_info(song_url[0], download = False)
            
            #Replace Youtube metadata with CSV metadata
            info['title'] = track_name
            info['artist'] = artist
            info['album'] = album
            info['release_year'] = str(year)
            
            #Downloads audio
            error_code = ydl.process_ie_result(info, download=True)