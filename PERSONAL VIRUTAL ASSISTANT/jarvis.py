import speech_recognition as aa
import pyttsx3
import pywhatkit
import datetime
import wikipedia
import tkinter as tk
from tkinter import scrolledtext

# Initialize speech recognizer and text-to-speech engine
listener = aa.Recognizer()
machine = pyttsx3.init()

def talk(text):
    machine.say(text)
    machine.runAndWait()

def input_instruction():
    instruction = ""
    try:
        with aa.Microphone() as origin:
            print("Listening....")
            speech = listener.listen(origin)
            instruction = listener.recognize_google(speech)  # Recognize speech from Google API
            instruction = instruction.lower()
            if "jarvis" in instruction:
                instruction = instruction.replace('jarvis', '')
                print(f"Instruction: {instruction}")
    except Exception as e:
        print(f"Error: {e}")
        talk("Sorry, I could not understand. Could you repeat?")
    return instruction

def process_command(instruction, output_text):
    # Display the command in the output box
    output_text.insert(tk.END, f"You: {instruction}\n")
    output_text.yview(tk.END)  # Scroll to the bottom

    # Check for commands
    if "play" in instruction:
        song = instruction.replace('play', "").strip()
        if song:
            talk(f"Playing {song}")
            pywhatkit.playonyt(song)
            output_text.insert(tk.END, f"Jarvis: Playing {song}\n")
        else:
            talk("Please specify a song to play.")
            output_text.insert(tk.END, f"Jarvis: Please specify a song to play.\n")

    elif 'time' in instruction:
        time = datetime.datetime.now().strftime('%I:%M %p')
        talk(f"Current time is {time}")
        output_text.insert(tk.END, f"Jarvis: Current time is {time}\n")

    elif 'date' in instruction:
        date = datetime.datetime.now().strftime('%d/%m/%Y')  # Ensure correct formatting
        talk(f"Today's date is {date}")
        output_text.insert(tk.END, f"Jarvis: Today's date is {date}\n")

    elif 'how are you' in instruction:
        talk('I am fine, how about you?')
        output_text.insert(tk.END, f"Jarvis: I am fine, how about you?\n")

    elif 'what is your name' in instruction:
        talk('I am Jarvis, what can I do for you?')
        output_text.insert(tk.END, f"Jarvis: I am Jarvis, what can I do for you?\n")

    elif 'who is' in instruction:
        human = instruction.replace('who is', "").strip()
        try:
            info = wikipedia.summary(human, 1)
            talk(info)
            output_text.insert(tk.END, f"Jarvis: {info}\n")
        except wikipedia.exceptions.DisambiguationError:
            talk("There were multiple results, please be more specific.")
            output_text.insert(tk.END, f"Jarvis: There were multiple results, please be more specific.\n")
        except wikipedia.exceptions.HTTPTimeoutError:
            talk("Sorry, I could not get the information right now.")
            output_text.insert(tk.END, f"Jarvis: Sorry, I could not get the information right now.\n")
        except Exception as e:
            talk("Sorry, I couldn't find any information.")
            output_text.insert(tk.END, f"Jarvis: Sorry, I couldn't find any information.\n")

    else:
        talk('Sorry, I didnt understand that. Could you repeat?')
        output_text.insert(tk.END, f"Jarvis: Sorry, I didnt understand that. Could you repeat?\n")

def on_listen_button_click(output_text):
    instruction = input_instruction()
    if instruction:
        process_command(instruction, output_text)

# Create the main window
root = tk.Tk()
root.title("Jarvis - Voice Assistant")
root.geometry("500x400")

# Change the background color of the window
root.configure(bg='lightblue')

# Create a text box for displaying the conversation
output_text = scrolledtext.ScrolledText(root, wrap=tk.WORD, width=60, height=15, bg='black', fg='white', font=("Arial", 12))
output_text.pack(pady=20)
output_text.insert(tk.END, "Jarvis: Hello! How can I assist you today?\n")
output_text.yview(tk.END)  # Scroll to the bottom

# Create a button to start listening for commands
listen_button = tk.Button(root, text="Start Listening", command=lambda: on_listen_button_click(output_text), width=20, bg='green', fg='white', font=("Arial", 12, "bold"))
listen_button.pack()

# Run the GUI loop
root.mainloop()
