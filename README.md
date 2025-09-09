# PowerPoint Remote Controller

A lightweight Flask application to remotely control PowerPoint presentations from your smartphone or any web-enabled device on the same local network.

## Features

- Secure login with hardcoded credentials (default: admin / 1234)
- Four main controls: Start, Stop, Next, Previous
- Color-coded, mobile-friendly, and responsive web interface
- Professional background design
- No user registration or cloud access

## Requirements

- Python 3.7+
- Windows OS (for keyboard control)

## Installation

1. Clone or download this repository.
2. Open a terminal in the project directory.
3. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

## Usage

1. Run the Flask app:
   ```
   python app.py
   ```
2. On your computer or mobile device (connected to the same Wi-Fi), open a browser and go to:
   ```
   http://<your-computer-ip>:5000
   ```
3. Login with the default credentials:
   - Username: `admin`
   - Password: `1234`
4. Use the controller page to start, stop, or navigate slides in your PowerPoint presentation.

## Notes

- The app must run on the same machine as PowerPoint.
- The keyboard library may require administrator privileges.
- For best results, use Chrome, Edge, or Safari.

## License

This project uses a royalty-free Unsplash image for the background. For educational and personal use only.
