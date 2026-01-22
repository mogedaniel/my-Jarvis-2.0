import os
from voice_engine import VoiceEngine
from beat_generator import BeatGenerator
from audio_mixer import AudioMixer

class LyricsBeatBot:
    def __init__(self):
        self.voice_engine = VoiceEngine()
        self.beat_generator = BeatGenerator()
        self.mixer = AudioMixer()
    
    def process_lyrics(self, lyrics: str, genre: str = "pop", voice_sample_path: str = None):
        """
        Process lyrics and generate song with beat and voice
        
        Args:
            lyrics: Song lyrics
            genre: Music genre (pop, hip-hop, rock, electronic, etc.)
            voice_sample_path: Path to voice sample for fine-tuning
        """
        # Fine-tune voice if sample provided
        if voice_sample_path:
            self.voice_engine.fine_tune_voice(voice_sample_path)
        
        # Generate beat for the genre
        beat_audio = self.beat_generator.create_beat(genre)
        
        # Synthesize vocals from lyrics
        vocal_audio = self.voice_engine.synthesize_lyrics(lyrics)
        
        # Mix beat and vocals
        final_audio = self.mixer.mix_audio(beat_audio, vocal_audio)
        
        return final_audio
    
    def save_output(self, audio_data, output_path: str):
        """Save generated audio to file"""
        self.mixer.save_audio(audio_data, output_path)

if __name__ == "__main__":
    bot = LyricsBeatBot()
    print("Lyrics Beat Bot initialized")
