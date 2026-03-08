import speech_recognition as sr

# Braille character mapping (Unicode)
braille_map = {
    'A': '⠁', 'B': '⠃', 'C': '⠉', 'D': '⠙', 'E': '⠑',
    'F': '⠋', 'G': '⠛', 'H': '⠓', 'I': '⠊', 'J': '⠚',
    'K': '⠅', 'L': '⠇', 'M': '⠍', 'N': '⠝', 'O': '⠕',
    'P': '⠏', 'Q': '⠟', 'R': '⠗', 'S': '⠎', 'T': '⠞',
    'U': '⠥', 'V': '⠧', 'W': '⠺', 'X': '⠭', 'Y': '⠽', 'Z': '⠵',
    ' ': ' ', '.': '⠲', ',': '⠂', '?': '⠦', '!': '⠖', '-': '⠤', "'": '⠄'
}

# Function to convert text to Braille
def text_to_braille(text):
    braille_output = ''
    for char in text.upper():
        braille_output += braille_map.get(char, '')  # Skip characters not in the map
    return braille_output

# Initialize recognizer
recognizer = sr.Recognizer()

# Use the default microphone with noise adjustment
with sr.Microphone() as source:
    print("🔈 Calibrating for ambient noise... Please wait.")
    recognizer.adjust_for_ambient_noise(source, duration=1)
    print("🎤 Listening... Speak now:")

    try:
        audio = recognizer.listen(source, timeout=5)

        # Convert speech to text using Google Speech Recognition
        text = recognizer.recognize_google(audio)
        print("\n🗣 You said:", text.upper())

        # Convert to Braille
        braille = text_to_braille(text)
        print("⠿ Braille Output:", braille)

    except sr.UnknownValueError:
        print("❌ Sorry, could not understand the audio.")
    except sr.RequestError:
        print("❌ Could not request results. Check your internet connection.")
    except sr.WaitTimeoutError:
        print("⌛ Timeout: No speech detected.")
