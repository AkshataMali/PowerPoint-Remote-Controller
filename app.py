from flask import Flask, render_template, request, redirect, url_for, session, flash
import os
import keyboard

app = Flask(__name__)
app.secret_key = os.urandom(24)

# Hardcoded credentials
USERNAME = 'admin'
PASSWORD = '1234'

@app.route('/', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        if username == USERNAME and password == PASSWORD:
            session['logged_in'] = True
            session['username'] = username
            return redirect(url_for('controller'))
        else:
            flash('Invalid credentials. Please try again.')
    return render_template('login.html')

@app.route('/controller', methods=['GET', 'POST'])
def controller():
    if not session.get('logged_in'):
        return redirect(url_for('login'))
    if request.method == 'POST':
        action = request.form.get('action')
        if action == 'start':
            keyboard.press_and_release('f5')
        elif action == 'stop':
            keyboard.press_and_release('esc')
        elif action == 'next':
            keyboard.press_and_release('right')
        elif action == 'prev':
            keyboard.press_and_release('left')
    return render_template('controller.html', username=session.get('username'))

@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('login'))

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
