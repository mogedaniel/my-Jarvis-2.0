import numpy as np
from scipy.io import wavfile

class AudioMixer:
    def __init__(self, sample_rate: int = 22050):
        self.sample_rate = sample_rate
    
    def mix_audio(self, beat: np.ndarray, vocals: np.ndarray) -> np.ndarray:
        """
        Mix beat and vocal tracks
        Adjust levels for balanced output
        """
        # Normalize both tracks
        beat_norm = self._normalize(beat)
        vocals_norm = self._normalize(vocals)
        
        # Pad shorter track
        max_len = max(len(beat_norm), len(vocals_norm))
        beat_padded = np.pad(beat_norm, (0, max_len - len(beat_norm)))
        vocals_padded = np.pad(vocals_norm, (0, max_len - len(vocals_norm)))
        
        # Mix with weighted levels (60% vocals, 40% beat)
        mixed = 0.6 * vocals_padded + 0.4 * beat_padded
        
        return mixed
    
    def _normalize(self, audio: np.ndarray) -> np.ndarray:
        """Normalize audio to [-1, 1] range"""
        max_val = np.max(np.abs(audio))
        if max_val == 0:
            return audio
        return audio / max_val
    
    def save_audio(self, audio: np.ndarray, output_path: str):
        """Save audio array to WAV file"""
        # Convert to 16-bit PCM
        audio_int16 = np.int16(audio * 32767)
        wavfile.write(output_path, self.sample_rate, audio_int16)
        print(f"Audio saved to {output_path}")
