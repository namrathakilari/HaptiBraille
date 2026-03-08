# 🤲 HaptiBraille – Real-Time Speech-to-Braille Watch Concept

> **Assistive Wearable Technology Concept** — Converting spoken words into Braille patterns in real time through haptic feedback on the wrist.

HaptiBraille is a wearable assistive device concept designed to help visually impaired individuals receive live audio input as tactile Braille feedback on their wrist — combining voice recognition, Braille character mapping, and haptic actuator technology in a watch form factor.

---

## 💡 Concept Overview

Visually impaired individuals often struggle to access real-time spoken information in environments like classrooms, meetings, or public spaces. HaptiBraille addresses this by:

- Capturing live speech through a microphone
- Converting it to Braille characters in real time
- Delivering the output as haptic vibration patterns on the wrist via a wearable watch

---

## 🚀 Features

| Feature | Description |
|---|---|
| 🎤 **Real-Time Speech Recognition** | Captures live audio using Google Speech Recognition |
| ⠿ **Speech-to-Braille Conversion** | Maps recognized text to Unicode Braille characters instantly |
| 🔇 **Noise Calibration** | Adjusts for ambient noise before listening for accurate recognition |
| ⌚ **Wearable Concept** | Designed for watch form factor with haptic actuators on the wrist |
| ♿ **Accessibility Focused** | Built entirely to assist visually impaired individuals |

---

## 🧠 How It Works

```
Microphone Input
      │
      ▼
Ambient Noise Calibration
      │
      ▼
Google Speech Recognition → Spoken Text
      │
      ▼
Braille Character Mapping (A-Z, punctuation)
      │
      ▼
Unicode Braille Output → Haptic Actuator Patterns on Wrist
```

---

## 🛠️ Tech Stack

| Component | Technology |
|---|---|
| Speech Recognition | [SpeechRecognition](https://pypi.org/project/SpeechRecognition/) + Google Speech API |
| Braille Mapping | Custom Unicode Braille character dictionary |
| Audio Input | PyAudio + default system microphone |
| Language | Python 3 |
| Concept Hardware | Haptic actuators in watch form factor (6-point Braille cell) |

---

## ⚙️ Setup & Usage

### Install Dependencies

```bash
pip install SpeechRecognition pyaudio
```

> On Windows, if PyAudio fails: `pip install pipwin` then `pipwin install pyaudio`

### Run

```bash
python braille.py
```

### Output Example

```
🔈 Calibrating for ambient noise... Please wait.
🎤 Listening... Speak now:

🗣 You said: HELLO WORLD
⠿ Braille Output: ⠓⠑⠇⠇⠕ ⠺⠕⠗⠇⠙
```

---

## ⠿ Braille Mapping

Supports full A–Z alphabet plus common punctuation:

| Character | Braille | Character | Braille |
|---|---|---|---|
| A | ⠁ | N | ⠝ |
| B | ⠃ | O | ⠕ |
| C | ⠉ | P | ⠏ |
| D | ⠙ | Q | ⠟ |
| E | ⠑ | R | ⠗ |
| F | ⠋ | S | ⠎ |
| G | ⠛ | T | ⠞ |
| H | ⠓ | U | ⠥ |
| I | ⠊ | V | ⠧ |
| J | ⠚ | W | ⠺ |
| K | ⠅ | X | ⠭ |
| L | ⠇ | Y | ⠽ |
| M | ⠍ | Z | ⠵ |
| `.` | ⠲ | `,` | ⠂ |
| `?` | ⠦ | `!` | ⠖ |
| `-` | ⠤ | `'` | ⠄ |

---

## 🔮 Future Scope

- Integrate with physical haptic actuator hardware (6-pin Braille cell motor array)
- Build a compact PCB for watch form factor
- Add support for numbers and Grade 2 Braille contractions
- Offline speech recognition for areas without internet connectivity
- Mobile app companion for configuration and settings

---

## 💰 Cost

| Component | Cost |
|---|---|
| Google Speech API | Free (basic usage) |
| Python + Libraries | Free |
| **Total (Software)** | **$0** |

---

## 📁 Project Structure

```
braille.py      # Core speech-to-Braille conversion script
README.md       # This file
```

---

## ♿ Impact

HaptiBraille aims to bridge the communication gap for visually impaired individuals in real-world environments — giving them silent, private, and real-time access to spoken information through the sense of touch.
