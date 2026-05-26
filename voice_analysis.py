import sounddevice as sd
from scipy.io.wavfile import write
import os

# Create recordings folder if it does not exist
if not os.path.exists("recordings"):
    os.makedirs("recordings")

# Recording settings
fs = 44100
seconds = 5

print("Recording will start now...")

# Record audio
audio = sd.rec(
    int(seconds * fs),
    samplerate=fs,
    channels=2
)

# Wait until recording is finished
sd.wait()

# Save audio file
write(
    "recordings/interview.wav",
    fs,
    audio
)

print("Recording saved successfully.")
