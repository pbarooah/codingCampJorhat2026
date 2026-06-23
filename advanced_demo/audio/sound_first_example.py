import numpy as np
import matplotlib.pyplot as plt
import sounddevice as sd

# Sample array
audio = np.array([
    0, 0.2, 0.5, 0.8, 1,
    0.8, 0.5, 0.2, 0,
   -0.2,-0.5,-0.8,-1,
   -0.8,-0.5,-0.2, 0,
    
])

# Visualize samples
plt.plot(audio)

plt.xlabel("Sample Number")
plt.ylabel("Amplitude")
plt.title("Audio Samples")

plt.show()

# Play the audio
sample_freq_Hz = 1000
sd.play(audio, sample_freq_Hz)
sd.wait()  # Wait until the sound has finished playing

