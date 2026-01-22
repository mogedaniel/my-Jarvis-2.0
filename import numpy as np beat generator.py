import numpy as np
from enum import Enum

class Genre(Enum):
    POP = "pop"
    HIP_HOP = "hip_hop"
    ROCK = "rock"
    ELECTRONIC = "electronic"
    R_AND_B = "r_and_b"

class BeatGenerator:
    def __init__(self, bpm: int = 120, sample_rate: int = 22050):
        self.bpm = bpm
        self.sample_rate = sample_rate
        self.beat_patterns = {
            Genre.POP: [1, 0, 0.5, 0, 1, 0, 0.5, 0],
            Genre.HIP_HOP: [1, 0, 0, 0.7, 0.5, 0, 0.8, 0],
            Genre.ROCK: [1, 0.3, 0.5, 0, 1, 0.3, 0.5, 0],
            Genre.ELECTRONIC: [1, 0.5, 0.5, 0.5, 1, 0.5, 0.5, 0.5],
            Genre.R_AND_B: [0.8, 0, 0.6, 0, 0.9, 0, 0.7, 0]
        }
    
    def create_beat(self, genre: str, duration: float = 30.0) -> np.ndarray:
        """Generate beat for specified genre"""
        try:
            genre_enum = Genre(genre.lower())
        except ValueError:
            genre_enum = Genre.POP
        
        pattern = self.beat_patterns[genre_enum]
        beat = self._synthesize_pattern(pattern, duration)
        return beat
    
    def _synthesize_pattern(self, pattern, duration):
        """Synthesize drum pattern into audio"""
        beat_duration = (60 / self.bpm) * 0.5  # Half beat
        samples_per_beat = int(self.sample_rate * beat_duration)
        
        beat_audio = np.array([], dtype=np.float32)
        num_repeats = int(duration / (beat_duration * len(pattern)))
        
        for _ in range(num_repeats):
            for intensity in pattern:
                beat_sample = self._generate_drum_hit(intensity, samples_per_beat)
                beat_audio = np.concatenate([beat_audio, beat_sample])
        
        return beat_audio
    
    def _generate_drum_hit(self, intensity: float, num_samples: int) -> np.ndarray:
        """Generate a drum hit sound"""
        if intensity == 0:
            return np.zeros(num_samples)
        
        # Simple kick drum synthesis
        t = np.linspace(0, 1, num_samples)
        freq = 150 * (1 - t)  # Pitch bend down
        drum = np.sin(2 * np.pi * freq * t) * np.exp(-3 * t)
        return drum * intensity
