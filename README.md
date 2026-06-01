# YouTube Audio Downloader

A Python script that automatically downloads audio from YouTube videos and converts them to MP3 format.

## Features

- 🎵 Download audio from YouTube videos
- 🔄 Batch download from a list of URLs
- 🎚️ Automatic conversion to MP3 format
- 📁 Organized output to a `downloads/` folder
- ⚡ Comment support (lines starting with `#` are ignored)
- 🔐 Chrome cookie support for authenticated content

## Requirements

- Python 3.6+
- FFmpeg
- yt-dlp

## Installation

### 1. Clone or download this project
```bash
git clone <repository-url>
cd auto-music-download-yt
```

### 2. Install Python dependencies
```bash
pip install yt-dlp
```

### 3. Install FFmpeg

**Windows (using Chocolatey):**
```bash
choco install ffmpeg
```

**Windows (using Winget):**
```bash
winget install FFmpeg
```

**Windows (manual installation):**
- Download from https://ffmpeg.org/download.html
- Add FFmpeg to your system PATH

**macOS (using Homebrew):**
```bash
brew install ffmpeg
```

**Linux (Ubuntu/Debian):**
```bash
sudo apt-get install ffmpeg
```

## Usage

### 1. Create a list of YouTube URLs

Edit `musics.txt` and add YouTube URLs, one per line:
```
https://www.youtube.com/watch?v=dQw4w9WgXcQ
https://www.youtube.com/watch?v=9bZkp7q19f0
https://www.youtube.com/watch?v=jNQXAC9IVRw
# This is a comment and will be skipped
```

### 2. Run the script

```bash
python script.py
```

### 3. Find your downloads

Downloaded MP3 files will be saved in the `downloads/` folder.

## File Structure

```
auto-music-download-yt/
├── script.py           # Main Python script
├── musics.txt          # List of YouTube URLs to download
├── downloads/          # Output folder for MP3 files
└── README.md           # This file
```

## Notes

- Lines starting with `#` in `musics.txt` are treated as comments and ignored
- Empty lines are also skipped
- The script uses Chrome cookies for authentication, so it can handle content that requires login
- Audio quality is set to 192kbps MP3 by default

## Troubleshooting

**Error: "FFmpeg is not installed or not in PATH"**
- Make sure FFmpeg is properly installed and added to your system PATH
- On Windows, restart PowerShell after installing FFmpeg
- Check that both `ffmpeg.exe` and `ffprobe.exe` are accessible

**Error: "yt-dlp is not installed"**
- Run `pip install yt-dlp` to install the missing package

**Videos failing to download**
- Check that the URL is a valid YouTube link
- Some videos may have regional restrictions or require login

## License

This project is provided as-is for personal use.
