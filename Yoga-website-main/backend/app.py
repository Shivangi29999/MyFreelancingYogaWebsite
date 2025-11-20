import sys
sys.path.append(r'C:\Users\acer\AppData\Roaming\Python\Python312\site-packages')

from flask import Flask, request, jsonify
from flask_cors import CORS
import requests

app = Flask(__name__)
# Enable CORS for React frontend (localhost for development)
CORS(app, origins=[
    "http://localhost:3000",
    "http://localhost:5000",
    "http://127.0.0.1:3000",
    "http://127.0.0.1:5000"
])

# Telegram bot configuratio'
CHAT_ID = '5992726590'
BOT_TOKEN = '8544814200:AAF_tSa5-x2ibQJTmJyOOAmCScLjlGYPg0o'
TELEGRAM_API_URL = f'https://api.telegram.org/bot{BOT_TOKEN}/sendMessage'

@app.route('/contact', methods=['POST'])
def contact():
    try:
        data = request.get_json()
        name = data.get('name')
        email = data.get('email')
        message = data.get('message')

        if not name or not email or not message:
            return jsonify({'message': 'All fields are required'}), 400

        # Format the message for Telegram
        telegram_message = f"New Contact Form Submission:\n\nName: {name}\nEmail: {email}\nMessage: {message}"

        # Send message to Telegram
        payload = {
            'chat_id': CHAT_ID,
            'text': telegram_message,
            'parse_mode': 'HTML'
        }

        response = requests.post(TELEGRAM_API_URL, json=payload)

        if response.status_code == 200:
            return jsonify({'message': 'Message sent successfully!'}), 200
        else:
            return jsonify({'message': 'Failed to send message to Telegram'}), 500

    except Exception as e:
        return jsonify({'message': f'Error: {str(e)}'}), 500

@app.route('/')
def home():
    return jsonify({'message': 'Backend is running!'})

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
