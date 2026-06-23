import numpy as np
import matplotlib.pyplot as plt
import sounddevice as sd

# Sample array
audio_short = np.array([
    0, 0.2, 0.5, 0.8, 1,
    0.8, 0.5, 0.2, 0,
   -0.2,-0.5,-0.8,-1,
   -0.8,-0.5,-0.2, 0,
    
])
# Repeat the array
audio = np.tile(audio_short, 500)

# Plot part of the sound wave
plt.plot(audio[1000:1200])
plt.xlabel("Sample Number")
plt.ylabel("Amplitude")
plt.title("Audio Samples")
plt.show()

# Play the audio
sample_freq_Hz = 1000
sd.play(audio, sample_freq_Hz)
sd.wait()  # Wait until the sound has finished playing

