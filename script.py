#!/usr/bin/env python3
"""
YouTube Audio Downloader
Downloads videos from URLs in musics.txt as audio files (MP3)
"""

import os
import sys
import shutil
from pathlib import Path

try:
    from yt_dlp import YoutubeDL
except ImportError:
    print("ERROR: yt-dlp is not installed.")
    print("Install it with: pip install yt-dlp")
    sys.exit(1)


def check_ffmpeg():
    """Check if FFmpeg is installed or find it in common locations."""
    # First check if FFmpeg is in PATH
    if shutil.which("ffmpeg") and shutil.which("ffprobe"):
        return True
    
    # Check common Windows installation paths
    common_paths = [
        r"C:\Program Files\ffmpeg\bin",
        r"C:\Program Files (x86)\ffmpeg\bin",
        r"C:\ffmpeg\bin",
        os.path.expanduser(r"~\ffmpeg\bin"),
        r"C:\tools\ffmpeg\bin",
    ]
    
    for path in common_paths:
        ffmpeg_path = os.path.join(path, "ffmpeg.exe")
        ffprobe_path = os.path.join(path, "ffprobe.exe")
        if os.path.exists(ffmpeg_path) and os.path.exists(ffprobe_path):
            # Add to PATH
            os.environ["PATH"] = path + os.pathsep + os.environ["PATH"]
            print(f"✅ Found FFmpeg at: {path}")
            return True
    
    print("=" * 60)
    print("ERROR: FFmpeg is not installed or not in PATH")
    print("=" * 60)
    print("\nFFmpeg is required to convert videos to MP3 format.")
    print("\nInstall FFmpeg:")
    print("  - Using Chocolatey: choco install ffmpeg")
    print("  - Using Winget: winget install FFmpeg")
    print("  - Manual: Download from https://ffmpeg.org/download.html")
    print("\nAfter installation, RESTART your PowerShell terminal completely")
    print("(close and open a new one) and try again.")
    print("=" * 60)
    return False


def read_urls_from_file(filename="musics.txt"):
    """Read YouTube URLs from the specified file."""
    urls = []
    try:
        with open(filename, "r") as file:
            for line in file:
                line = line.strip()
                if line and not line.startswith("#"):  # Skip empty lines and comments
                    urls.append(line)
        return urls
    except FileNotFoundError:
        print(f"ERROR: {filename} not found in the current directory.")
        return []


def download_audio(url, output_path="downloads"):
    """Download audio from a YouTube URL."""
    # Create output directory if it doesn't exist
    Path(output_path).mkdir(exist_ok=True)
    
    # Configure yt-dlp options
    ydl_opts = {
        "format": "bestaudio/best",
        "postprocessors": [
            {
                "key": "FFmpegExtractAudio",
                "preferredcodec": "mp3",
                "preferredquality": "192",
            }
        ],
        "outtmpl": os.path.join(output_path, "%(title)s"),
        "quiet": False,
        "no_warnings": False,
        "cookies_from_browser": "chrome",  # Use Chrome cookies for authentication
    }
    
    try:
        with YoutubeDL(ydl_opts) as ydl:
            print(f"📥 Downloading: {url}")
            info = ydl.extract_info(url, download=True)
            filename = ydl.prepare_filename(info)
            print(f"✅ Successfully downloaded: {info.get('title', 'Unknown')}")
            return True
    except Exception as e:
        print(f"❌ Failed to download {url}: {str(e)}")
        return False


def main():
    """Main function to orchestrate the download process."""
    print("=" * 60)
    print("YouTube Audio Downloader")
    print("=" * 60)
    
    # Check if FFmpeg is installed
    if not check_ffmpeg():
        return
    
    # Read URLs from musics.txt
    urls = read_urls_from_file("musics.txt")
    
    if not urls:
        print("No URLs found in musics.txt")
        return
    
    print(f"\nFound {len(urls)} URL(s) to download\n")
    
    # Download each URL
    successful = 0
    failed = 0
    
    for i, url in enumerate(urls, 1):
        print(f"\n[{i}/{len(urls)}]", end=" ")
        if download_audio(url):
            successful += 1
        else:
            failed += 1
    
    # Print summary
    print("\n" + "=" * 60)
    print("Download Summary")
    print("=" * 60)
    print(f"✅ Successful: {successful}")
    print(f"❌ Failed: {failed}")
    print(f"Total: {len(urls)}")
    print(f"\n📁 Audio files saved in: downloads/")
    print("=" * 60)


if __name__ == "__main__":
    main()
