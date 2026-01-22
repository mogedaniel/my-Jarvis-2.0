import customtkinter as ctk
import requests
import pygame
from pydub import AudioSegment
import os
import tempfile
import threading
import subprocess

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

class MusicBotApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Smart Music Bot")
        self.geometry("500x400")
        self.resizable(False, False)

        # URL input
        self.url_label = ctk.CTkLabel(self, text="Enter Song URL:")
        self.url_label.pack(pady=10)
        self.url_entry = ctk.CTkEntry(self, width=400)
        self.url_entry.pack(pady=5)

        # Install Dependencies button
        self.install_button = ctk.CTkButton(self, text="Install Dependencies", command=self.install_dependencies)
        self.install_button.pack(pady=10)

        # Download button
        self.download_button = ctk.CTkButton(self, text="Download & Convert", command=self.download_song)
        self.download_button.pack(pady=10)

        # Progress label
        self.progress_label = ctk.CTkLabel(self, text="")
        self.progress_label.pack(pady=5)

        # Playback controls
        self.play_button = ctk.CTkButton(self, text="Play", command=self.play_song, state="disabled")
        self.play_button.pack(side="left", padx=20, pady=20)
        self.pause_button = ctk.CTkButton(self, text="Pause", command=self.pause_song, state="disabled")
        self.pause_button.pack(side="left", padx=20, pady=20)
        self.stop_button = ctk.CTkButton(self, text="Stop", command=self.stop_song, state="disabled")
        self.stop_button.pack(side="left", padx=20, pady=20)

        # Initialize pygame
        pygame.mixer.init()
        self.temp_file = None

    def install_dependencies(self):
        self.progress_label.configure(text="Installing dependencies...")
        self.install_button.configure(state="disabled")
        threading.Thread(target=self._run_install).start()

    def _run_install(self):
        try:
            result = subprocess.run(["pip", "install", "-r", "requirements.txt"], capture_output=True, text=True)
            if result.returncode == 0:
                self.progress_label.configure(text="Dependencies installed successfully.")
            else:
                self.progress_label.configure(text=f"Installation failed: {result.stderr}")
        except Exception as e:
            self.progress_label.configure(text=f"Error: {str(e)}")
        finally:
            self.install_button.configure(state="normal")

    def download_song(self):
        url = self.url_entry.get()
        if not url:
            self.progress_label.configure(text="Please enter a valid URL.")
            return

        self.progress_label.configure(text="Downloading...")
        self.download_button.configure(state="disabled")

        # Run download in a thread to avoid freezing GUI
        threading.Thread(target=self._download_and_convert, args=(url,)).start()

    def _download_and_convert(self, url):
        try:
            # Use yt-dlp to download audio from URL (e.g., YouTube)
            import yt_dlp
            ydl_opts = {
                'format': 'bestaudio/best',
                'outtmpl': tempfile.mktemp(suffix='.webm'),
                'postprocessors': [{
                    'key': 'FFmpegExtractAudio',
                    'preferredcodec': 'mp3',
                    'preferredquality': '192',
                }],
            }
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                info = ydl.extract_info(url, download=True)
                self.temp_file = ydl.prepare_filename(info).replace('.webm', '.mp3')

            self.progress_label.configure(text="Download complete. Ready to play.")
            self.play_button.configure(state="normal")
            self.pause_button.configure(state="normal")
            self.stop_button.configure(state="normal")
        except Exception as e:
            self.progress_label.configure(text=f"Error: {str(e)}")
        finally:
            self.download_button.configure(state="normal")

    def play_song(self):
        if self.temp_file and os.path.exists(self.temp_file):
            pygame.mixer.music.load(self.temp_file)
            pygame.mixer.music.play()

    def pause_song(self):
        pygame.mixer.music.pause()

    def stop_song(self):
        pygame.mixer.music.stop()

if __name__ == "__main__":
    app = MusicBotApp()
    app.mainloop()
