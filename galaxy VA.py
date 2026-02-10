import speech_recognition as sr
import pyttsx3
import wikipedia
import pywhatkit
import datetime
import tkinter as tk
from threading import Thread
from PIL import Image, ImageTk

# ---------------- Voice Setup ----------------
listener = sr.Recognizer()
engine = pyttsx3.init()
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[1].id)
engine.setProperty('rate', 165)

# ---------------- UI Functions ----------------
def speak(text):
    add_galaxy_bubble(text)
    engine.say(text)
    engine.runAndWait()

def add_user_bubble(text):
    bubble = tk.Label(
        chat_area,
        text=text,
        bg="#DCF8C6",
        fg="black",
        wraplength=320,
        justify="left",
        padx=10,
        pady=6
    )

    bubble.pack(anchor="e", pady=4, padx=10)

def add_galaxy_bubble(text):
    bubble = tk.Label(
        chat_area,
        text=text,
        bg="#E6D9FF",
        fg="black",
        wraplength=320,
        justify="left",
        padx=10,
        pady=6
    )

    bubble.pack(anchor="w", pady=4, padx=10)
    chat_canvas.update()
    chat_canvas.yview_moveto(1)

# ---------------- Voice Input ----------------
def take_command():
    try:
        with sr.Microphone() as source:
            add_galaxy_bubble("Listening...")
            audio = listener.listen(source)
            command = listener.recognize_google(audio).lower()
            add_user_bubble(command)

            if "galaxy" in command:
                command = command.replace("galaxy", "")
            return command
    except:
        speak("Sorry, I didn't understand.")
        return ""

# ---------------- Main Logic ----------------
def run_galaxy():
    command = take_command()

    if "play" in command:
        song = command.replace("play", "")
        speak("Playing " + song)
        pywhatkit.playonyt(song)

    elif "hello" in command or "hi" in command:
        speak("Hello! Nice to talk with you 😊")

    elif "what can you do" in command:
        speak("I can play songs, tell time and date, and answer questions about people.")

    elif "tell me a joke" in command:
        speak("Why do programmers love dark mode? Because light attracts bugs!")

    elif "motivate me" in command:
        speak("Believe in yourself. You are learning and growing every day ❤️")

    elif "time" in command:
        time_now = datetime.datetime.now().strftime('%I:%M %p')
        speak("The time is " + time_now)

    elif "date" in command:
        date_now = datetime.datetime.now().strftime('%d %B %Y')
        speak("Today's date is " + date_now)

    elif "how are you" in command:
        speak("I am doing great and happy to talk with you 💜")

    elif "what is your name" in command:
        speak("My name is Galaxy, your AI girl assistant.")

    elif "who is" in command:
        person = command.replace("who is", "").replace("about", "").strip()
        try:
            wikipedia.set_lang("en")
            info = wikipedia.summary(person, sentences=2, auto_suggest=False)
            speak(info)
        except wikipedia.exceptions.DisambiguationError as e:
            speak("There are multiple people with this name. Please be more specific.")
        except wikipedia.exceptions.PageError:
            speak("Sorry, I couldn't find information about that person.")
            
    elif "cook" in command or "recipe" in command or "how to make" in command or "make" in command:
        dish = (
            command.replace("cook", "")
                   .replace("recipe", "")
                   .replace("how to make", "")
                   .replace("make", "")
                   .strip()
        )

    if dish:
        speak(f"Showing you how to cook {dish}")
        pywhatkit.playonyt(f"how to cook {dish}")
    else:
        speak("Please tell me the dish name.")


# ---------------- Thread ----------------
def start_assistant():
    Thread(target=run_galaxy).start()

# ---------------- UI Setup ----------------
root = tk.Tk()
root.title("Galaxy – AI Girl Assistant")
root.geometry("900x520")
root.minsize(900, 520)
root.resizable(False, False)
root.configure(bg="#F4ECFF")
root.resizable(False, False)

# Left Panel (Girl Image)
left_frame = tk.Frame(root, bg="#F4ECFF", width=260)
left_frame.pack(side="left", fill="y")
left_frame.pack_propagate(False)



from PIL import Image, ImageTk

def load_girl_image():
    root.update_idletasks()

    frame_width = left_frame.winfo_width()
    if frame_width < 100:
        frame_width = 260

    img = Image.open("voice.jfif")  # your mic-wave image

    # 🔥 resize by WIDTH, keep aspect ratio
    ratio = frame_width / img.width
    new_height = int(img.height * ratio)

    img = img.resize((frame_width, new_height), Image.LANCZOS)

    return ImageTk.PhotoImage(img)


girl_img = load_girl_image()

img_label = tk.Label(left_frame, bg="#F4ECFF")
img_label.pack(expand=True)

img_label.config(image=girl_img)
img_label.image = girl_img  # IMPORTANT


name_label = tk.Label(
    left_frame,
    text="Galaxy 👧\nAI Voice Assistant",
    font=("Comic Sans MS", 12, "bold"),
    bg="#F4ECFF",
    fg="#6A0DAD"
)
name_label.pack()

# Right Panel (Chat)
right_frame = tk.Frame(root, bg="#F4ECFF")
right_frame.pack(side="right", fill="both", expand=True)

chat_canvas = tk.Canvas(right_frame, bg="#F4ECFF", highlightthickness=0)
scrollbar = tk.Scrollbar(right_frame, orient="vertical", command=chat_canvas.yview)
chat_area = tk.Frame(chat_canvas, bg="#F4ECFF")

chat_area.bind(
    "<Configure>",
    lambda e: chat_canvas.configure(scrollregion=chat_canvas.bbox("all"))
)

chat_canvas.create_window((0, 0), window=chat_area, anchor="nw")
chat_canvas.configure(yscrollcommand=scrollbar.set)

chat_canvas.pack(side="left", fill="both", expand=True)
scrollbar.pack(side="right", fill="y")

# Button
talk_btn = tk.Button(
    root,
    text="🎤",
    font=("Comic Sans MS", 14, "bold"),
    bg="#6A0DAD",
    fg="white",
    padx=20,
    pady=8,
    command=start_assistant
)
talk_btn.pack(pady=10)

# Welcome
add_galaxy_bubble("Hi! I’m Galaxy 💫 Click the mic and talk to me!")

root.mainloop()







