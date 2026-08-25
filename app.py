# Aakash's Virtual Assistant Web App
# College Project - CSE Department
# Flask + SocketIO + Speech Recognition

from flask import Flask, render_template, request, jsonify
from flask_socketio import SocketIO, emit
import datetime
import speech_recognition as sr
import pyttsx3
import wikipedia
import webbrowser
import threading
import json

app = Flask(__name__)
app.config['SECRET_KEY'] = 'my_virtual_assistant_key'
socketio = SocketIO(app, cors_allowed_origins="*")

# Text-to-speech setup
tts_engine = pyttsx3.init('sapi5')
voices = tts_engine.getProperty('voices')
if voices:
    tts_engine.setProperty('voice', voices[0].id)
tts_engine.setProperty('rate', 150)

# Variables for managing state
listening_state = False
chat_messages = []

def speak_text(message):
    # Function to convert text to speech
    try:
        tts_engine.say(message)
        tts_engine.runAndWait()
    except:
        pass

def get_greeting():
    # Returns greeting based on current time
    current_hour = int(datetime.datetime.now().hour)
    if current_hour < 12:
        greeting = "Good Morning Ankit!"
    elif current_hour < 18:
        greeting = "Good Afternoon Ankit"
    else:
        greeting = "Good Evening Ankit"
    
    full_message = f"{greeting} I am your Virtual Assistant, how may I help you?"
    speak_text(full_message)
    return full_message

def listen_for_speech():
    # Function to capture and convert speech to text
    recognizer = sr.Recognizer()
    try:
        with sr.Microphone() as mic:
            socketio.emit('status', {'status': 'listening', 'message': 'Listening...'})
            recognizer.pause_threshold = 1
            recognizer.energy_threshold = 300
            audio_data = recognizer.listen(mic, timeout=5)
        
        socketio.emit('status', {'status': 'processing', 'message': 'Processing...'})
        speech_text = recognizer.recognize_google(audio_data, language="en-in")
        socketio.emit('status', {'status': 'recognized', 'message': f'You said: {speech_text}'})
        return speech_text.lower()
    except sr.WaitTimeoutError:
        return "timeout"
    except Exception:
        socketio.emit('status', {'status': 'error', 'message': 'Could not understand. Please try again.'})
        return "none"

def handle_user_command(user_input):
    # Process different types of commands
    reply = ""
    
    if 'youtube' in user_input:
        if 'search' in user_input:
            search_query = user_input.replace("youtube", "").replace("search", "").strip()
            webbrowser.open(f"https://www.youtube.com/results?search_query={search_query}")
            reply = f"Searching YouTube for: {search_query}"
        else:
            webbrowser.open("https://www.youtube.com/")
            reply = "Opening YouTube"
    
    elif 'search' in user_input and 'youtube' not in user_input:
        search_query = user_input.replace("search", "").strip()
        webbrowser.open(f"https://www.youtube.com/results?search_query={search_query}")
        reply = f"Searching YouTube for: {search_query}"
    
    elif 'wikipedia' in user_input:
        webbrowser.open("https://www.wikipedia.org")
        search_query = user_input.replace("wikipedia", "").strip()
        try:
            wiki_result = wikipedia.summary(search_query, sentences=2)
            reply = f"According to Wikipedia: {wiki_result}"
        except:
            reply = f"Searching Wikipedia for: {search_query}"
    
    elif 'facebook' in user_input:
        webbrowser.open("https://www.facebook.com")
            
    elif 'stackoverflow' in user_input:
        webbrowser.open("https://stackoverflow.com")
        reply = "Opening Stack Overflow"
    
    elif 'google' in user_input:
        search_query = user_input.replace("google", "").replace("search", "").strip()
        webbrowser.open(f"https://www.google.com/search?q={search_query}")
        reply = f"Searching Google for: {search_query}"
    
    elif 'time' in user_input:
        current_time = datetime.datetime.now().strftime("%H:%M")
        reply = f"The time is {current_time}"
    
    elif 'stop' in user_input or 'exit' in user_input:
        reply = "Thank you! Goodbye!"
        global listening_state
        listening_state = False
    
    else:
        reply = "I didn't understand that command. Try saying something else."
    
    speak_text(reply)
    return reply

# Flask routes
@app.route('/')
def home():
    return render_template('index.html')

@app.route('/api/greet')
def api_greet():
    greeting_message = get_greeting()
    return jsonify({'message': greeting_message})

@app.route('/api/text_command', methods=['POST'])
def handle_text_input():
    request_data = request.json
    user_query = request_data.get('query', '').lower()
    
    if user_query:
        bot_response = handle_user_command(user_query)
        chat_messages.append({
            'type': 'user',
            'message': user_query,
            'timestamp': datetime.datetime.now().strftime("%H:%M:%S")
        })
        chat_messages.append({
            'type': 'assistant',
            'message': bot_response,
            'timestamp': datetime.datetime.now().strftime("%H:%M:%S")
        })
        
        return jsonify({
            'response': bot_response,
            'conversation': chat_messages[-10:]
        })
    
    return jsonify({'error': 'No query provided'})

# SocketIO event handlers
@socketio.on('start_listening')
def start_voice_listening():
    global listening_state
    listening_state = True
    
    def voice_loop():
        while listening_state:
            voice_input = listen_for_speech()
            
            if voice_input == "timeout":
                emit('status', {'status': 'waiting', 'message': 'Listening timeout. Click to try again.'})
                break
            elif voice_input != "none" and voice_input != "timeout":
                emit('user_input', {'query': voice_input})
                assistant_reply = handle_user_command(voice_input)
                
                chat_messages.append({
                    'type': 'user',
                    'message': voice_input,
                    'timestamp': datetime.datetime.now().strftime("%H:%M:%S")
                })
                chat_messages.append({
                    'type': 'assistant',
                    'message': assistant_reply,
                    'timestamp': datetime.datetime.now().strftime("%H:%M:%S")
                })
                
                emit('assistant_response', {
                    'response': assistant_reply,
                    'conversation': chat_messages[-10:]
                })
                
                if 'stop' in voice_input or 'exit' in voice_input:
                    break
    
    voice_thread = threading.Thread(target=voice_loop)
    voice_thread.daemon = True
    voice_thread.start()

@socketio.on('stop_listening')
def stop_voice_listening():
    global listening_state
    listening_state = False
    emit('status', {'status': 'stopped', 'message': 'Voice recognition stopped'})

@socketio.on('get_conversation')
def get_chat_history():
    emit('conversation_history', {'conversation': chat_messages[-20:]})

# Run the application
if __name__ == '__main__':
    socketio.run(app, debug=True, host='localhost', port=5000)
