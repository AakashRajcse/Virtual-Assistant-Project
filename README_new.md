# Virtual Assistant Project

**Student**: Aakash Raj 
**Course**: Computer Science Engineering  
**Project Type**: Web-based Voice Assistant  
**Technology**: Python Flask, JavaScript, HTML/CSS

## Overview

This project is a web-based virtual assistant that can understand voice commands and perform various tasks like opening websites, searching the internet, and providing information.

## Features

- Voice recognition using microphone
- Text-to-speech responses
- Web search capabilities
- Website shortcuts
- Modern web interface
- Real-time communication

## Supported Commands

- "Open YouTube" - Opens YouTube website
- "Search [topic]" - Searches on YouTube/Google
- "Open Google" - Opens Google search
- "Open Facebook" - Opens Facebook
- "Open StackOverflow" - Opens StackOverflow
- "Search Wikipedia [topic]" - Gets information from Wikipedia  
- "What time is it" - Shows current time
- "Stop" - Ends the session

## Installation

1. Install Python 3.7 or higher
2. Install required packages:
   ```
   pip install -r requirements.txt
   ```
3. Run the application:
   ```
   python main.py
   ```
4. Open browser and go to: http://localhost:5000

## Technology Used

- **Backend**: Python Flask framework
- **Frontend**: HTML5, CSS3, JavaScript
- **Real-time Communication**: WebSockets (SocketIO)
- **Speech Recognition**: Google Speech Recognition API
- **Text-to-Speech**: Windows SAPI (pyttsx3)

## File Structure

```
project/
├── main.py           # Application launcher
├── app.py            # Main Flask application
├── requirements.txt  # Python dependencies
├── templates/
│   └── index.html    # Web interface
└── README.md        # This file
```

## How It Works

1. User clicks microphone button or types command
2. Speech is converted to text using Google's API
3. Command is processed by Python backend
4. Appropriate action is taken (opening websites, searching, etc.)
5. Response is sent back to user via speech and text

## Future Enhancements

- Add more voice commands
- Integrate with more APIs
- Improve speech recognition accuracy
- Add user authentication
- Mobile app version

## Course Learning Outcomes

This project demonstrates:
- Web development using Flask
- JavaScript and DOM manipulation
- API integration
- Speech processing
- Real-time web applications
- User interface design

---
*Submitted as part of CSE course requirements*
