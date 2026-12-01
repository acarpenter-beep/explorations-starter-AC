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


#Arguments I will eventually add in the function from main (URL, MP3_file_path)
def download_audio():
    #Test URL and MP3 file path location to mimic user input
    test_url = ['https://music.youtube.com/playlist?list=PLX26q88pIDiw']
    test_file_path = "C:/Users/acecc/OneDrive/Documents/CSC110/MP3_Storage"
    
    #Configure desired yt_dlp settings as a list containing a dictionary using help page https://man.archlinux.org/man/yt-dlp.1
    ydl_opts = {'format' : 'mp3/bestaudio/best',
                'outtmpl' : test_file_path + '/%(title)s.%(ext)s',
                #Tells ydl_opts where my ffmeg package is installed
                    #(I had to download the FFmpeg program using windows version of https://www.gyan.dev/ffmpeg/builds/)
                'ffmpeg_location' : r"C:\Users\acecc\OneDrive\Documents\CSC110\ffmpeg-2026-11-26-git-17de9f8597-essentials_build\bin",
                
    'postprocessors': [{
        'key' : 'FFmpegExtractAudio',
        'preferredcodec': 'mp3'
        }]
    }
    #Call to download audio from videos
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        error_code = ydl.download(test_url)


download_audio()


# if __name__ == "__main__":
#     main()