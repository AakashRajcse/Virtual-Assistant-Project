# Virtual Assistant Project by Aakash
# College Project - Python Flask Web Application
# Created: Nov 2025

import sys

def main():
    print("Starting Virtual Assistant...")
    print("-" * 40)
    print("Server will run on: http://localhost:5000")
    print("Voice and text commands supported")
    print("-" * 40)
    
    try:
        from app import socketio, app
        print("Flask app loaded successfully")
        print("Starting server... (Press Ctrl+C to stop)")
        socketio.run(app, debug=False, host='localhost', port=5000)
    
    except KeyboardInterrupt:
        print("\nServer stopped")
    except ImportError as e:
        print(f"Error importing modules: {e}")
        print("Run: pip install -r requirements.txt")
        sys.exit(1)
    except Exception as e:
        print(f"Application error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()