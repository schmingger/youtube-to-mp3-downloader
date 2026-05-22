from pytube import YouTube
from moviepy.editor import AudioFileClip
import os

def download_youtube_to_mp3(youtube_url,output_path=r'C:\Users\james\Downloads'):
    try:
        yt = YouTube(youtube_url)
        print(f"Downloading: {yt.title}")

        # Download the highest quality audio stream
        audio_stream = yt.streams.filter(only_audio=True).first()
        downloaded_file = audio_stream.download(output_path=output_path)
        print(f"Downloaded to: {downloaded_file}")

        # Convert to .mp3 using moviepy
        mp3_filename = os.path.splitext(downloaded_file)[0] + '.mp3'
        print(f"Converting to MP3...")

        audio_clip = AudioFileClip(downloaded_file)
        audio_clip.write_audiofile(mp3_filename)
        audio_clip.close()

        # Optional: remove the original file
        os.remove(downloaded_file)

        print(f"Saved MP3 as: {mp3_filename}")
    except Exception as e:
        print(f"Error: {e}")

# Example usage
if __name__ == "__main__":
    url = input("Enter YouTube URL: https://www.youtube.com/watch?v=gvunApwKIiY")
    download_youtube_to_mp3(url)
