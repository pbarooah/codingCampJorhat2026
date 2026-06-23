# ============================================
# Simple Melody Generation and Playback
# ============================================

import numpy as np
import sounddevice as sd

# Parameters
sample_freq_Hz = 44100
duration = 0.5


''' frequencies of the sa re ga ma... in Hz:
    261.63,  # Sa/Do  = C4 (Middle C)
    293.66,  # Re/Re  = D4
    329.63,  # Ga/Mi  = E4
    349.23,  # Ma/Fa  = F4
    392.00,  # Pa/Sol = G4
    440.00,  # Dha/La  = A4
    493.88,  # Ni/Ti  = B4
    523.25   # Sa./Do  = C5
'''

Sa, Re, Ga, Ma, Pa, Dha, Ni, Sa = 261.63, 293.66, 329.63, 349.23, 392.0, 440.0, 493.88, 523.25
Dha_low = 220

# Frequencies of notes in the melody
# in Raag Bhopali
notes_freq_Hz = [Ga, Ga, Dha, Pa, Ga, Re, Ga, Re, Sa, Dha_low, Sa, Re, Ga, Ga]


# Empty signal
melody = np.array([])

# Generate melody
for f in notes_freq_Hz:

    t = np.linspace(0, duration, int(sample_freq_Hz * duration))

    wave = np.sin(2 * np.pi * f * t)

    melody = np.concatenate((melody, wave))

# Play the audio
sd.play(melody, sample_freq_Hz)
sd.wait()  # Wait until the sound has finished playing