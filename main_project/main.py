import sys
import threading
import webbrowser
from dotenv import load_dotenv #type:ignore
import os
load_dotenv()
import speech_recognition as sr
import pyttsx3
import musiclibrary
from PyQt6.QtCore import Qt, QMetaObject #type:ignore
from groq import Groq #type:ignore
from PyQt6.QtWidgets import ( #type:ignore
    QApplication,
    QWidget,
    QLabel,
    QPushButton,
    QTextEdit,
    QVBoxLayout,
)
from PyQt6.QtGui import QFont #type:ignore


# INITIALIZATION
client = Groq(api_key=os.getenv("GROQ_API_KEY"))
recognizer = sr.Recognizer()


class LeoUI(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("LEO Voice Assistant")
        self.setGeometry(300, 100, 700, 600)

        # UI (UNCHANGED)
        self.setStyleSheet("""
            QWidget { background-color: #1e1b2e; color: white; }
            QLabel { color: #d8b4fe; }
            QTextEdit {
                background-color: #2a2438;
                border: 2px solid #9333ea;
                border-radius: 10px;
                padding: 10px;
                color: white;
                font-size: 14px;
            }
            QPushButton {
                background-color: #9333ea;
                color: white;
                border-radius: 12px;
                padding: 12px;
                font-size: 16px;
                font-weight: bold;
            }
            QPushButton:hover { background-color: #a855f7; }
            QPushButton:pressed { background-color: #7e22ce; }
        """)

        layout = QVBoxLayout()

        self.title_label = QLabel("LEO AI Voice Assistant")
        self.title_label.setFont(QFont("Arial", 24, QFont.Weight.Bold))
        self.title_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.status_label = QLabel("Status: Online")
        self.status_label.setFont(QFont("Arial", 14))
        self.status_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.console = QTextEdit()
        self.console.setReadOnly(True)

        self.start_button = QPushButton("START LISTENING")
        self.start_button.clicked.connect(self.start_leo_thread)

        layout.addWidget(self.title_label)
        layout.addWidget(self.status_label)
        layout.addWidget(self.console)
        layout.addWidget(self.start_button)

        self.setLayout(layout)

        # ✅ FIX: runtime controls
        self.running = True
        self.engine = pyttsx3.init()

    # LOG
    def log(self, text):
        self.console.append(text)

    # SPEAK
    def speak(self, text):
        self.log(f"LEO: {text}")
        
        # Run speech in a sub-function to ensure the engine 
        # is destroyed immediately after use, releasing the thread lock.
        def _speak_internal():
            try:
                engine = pyttsx3.init()
                # Optional: Adjust rate if he speaks too fast
                engine.setProperty('rate', 175) 
                engine.say(text)
                engine.runAndWait()
                # Explicitly stop and delete to free system resources
                engine.stop()
                # del engine 
            except Exception as e:
                print(f"Internal Speech Error: {e}")

        # Execute speech in a temporary internal thread 
        # so it doesn't block the main LEO logic
        speech_thread = threading.Thread(target=_speak_internal)
        speech_thread.start()
        speech_thread.join() # Wait for him to finish talking before listening again

    # LISTEN
    def listen(self):
        try:
            with sr.Microphone() as source:
                self.status_label.setText("Status: Listening...")
                recognizer.adjust_for_ambient_noise(source, duration=0.5)

                audio = recognizer.listen(source, timeout=5, phrase_time_limit=4)

            self.status_label.setText("Status: Recognizing...")
            command = recognizer.recognize_google(audio)

            self.log(f"YOU: {command}")
            return command.lower()

        except:
            self.status_label.setText("Status: Online")
            return ""

    # AI
    def get_ai_response(self, user_input):
        try:
            completion = client.chat.completions.create(
                model="llama-3.1-8b-instant",
                messages=[{"role": "user", "content": user_input}]
            )
            return completion.choices[0].message.content
        except:
            return "I am having trouble connecting to my AI brain."

    # WAKE WORD
    def detect_wake_word(self):
        self.log("System: Wake word detection active.")
        while self.running:
            try:
                with sr.Microphone() as source:
                    recognizer.adjust_for_ambient_noise(source, duration=0.5)
                    # Use a shorter timeout for wake word to keep it responsive
                    audio = recognizer.listen(source, timeout=None, phrase_time_limit=3)

                text = recognizer.recognize_google(audio).lower()
                
                if "leo" in text:
                    self.speak("Yes?")
                    self.run_leo_session() 
                    # After session ends (timeout or command), it returns here
            
            except sr.UnknownValueError:
                # This just means it heard background noise it didn't understand
                continue
            except Exception as e:
                self.log(f"Error: {e}")
                continue

        while self.running:
            try:
                with sr.Microphone() as source:
                    # Low energy threshold helps with wake word detection
                    recognizer.dynamic_energy_threshold = True 
                    audio = recognizer.listen(source, timeout=None, phrase_time_limit=3)

                text = recognizer.recognize_google(audio).lower()
                self.log(f"Heard: {text}")

                if "leo" in text:
                    self.speak("Yes?")
                    # This enters the command mode
                    self.run_leo_session() 
                    # After run_leo_session finishes, it comes back here 
                    # to wait for "Leo" again.
            except Exception as e:
                continue
        while self.running:
            try:
                with sr.Microphone() as source:
                    recognizer.adjust_for_ambient_noise(source, duration=0.5)
                    audio = recognizer.listen(source, timeout=5, phrase_time_limit=3)

                text = recognizer.recognize_google(audio).lower()
                self.log(f"Heard: {text}")

                if "leo" in text:
                    self.speak("Yes?")
                    self.run_leo_session()

            except:
                continue

    # MAIN LOOP
    def run_leo_session(self):
        while self.running:
            command = self.listen()

            if not command:
                continue

            # ✅ EXIT FIX (NO FREEZE)
            if (
                "exit" in command
                or "stop" in command
                or "goodbye" in command
                or "bye" in command
            ):
                self.speak("Goodbye")

                self.running = False

                try:
                    self.engine.stop()
                except:
                    pass

                QMetaObject.invokeMethod(
                    QApplication.instance(),
                    "quit",
                    Qt.ConnectionType.QueuedConnection
                )

                return

            elif "open youtube" in command:
                self.speak("Opening YouTube")
                webbrowser.open("https://youtube.com")

            elif "open google" in command:
                self.speak("Opening Google")
                webbrowser.open("https://google.com")

            elif command.startswith("play"):
                song = command.replace("play", "").strip()

                if song in musiclibrary.music:
                    self.speak(f"Playing {song}")
                    webbrowser.open(musiclibrary.music[song])
                else:
                    self.speak("Song not found")

            else:
                answer = self.get_ai_response(command)
                self.speak(answer)

    # THREAD
    def start_leo_thread(self):
        self.start_button.setText("LISTENING FOR 'LEO'")
        self.start_button.setEnabled(False)

        thread = threading.Thread(
            target=self.detect_wake_word,
            daemon=True
        )
        thread.start()


# RUN
if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = LeoUI()
    window.show()
    sys.exit(app.exec())