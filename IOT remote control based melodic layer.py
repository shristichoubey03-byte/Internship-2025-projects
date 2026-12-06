from flask import Flask, render_template_string, request
import pygame
import os

# Initialize pygame mixer for sound playback
pygame.mixer.init()

# Flask setup
app = Flask(__name__)

# Load available sounds
SOUND_FOLDER = "sounds"
melodies = {
    'note1': os.path.join(SOUND_FOLDER, 'note1.wav'),
    'note2': os.path.join(SOUND_FOLDER, 'note2.wav'),
    'note3': os.path.join(SOUND_FOLDER, 'note3.wav')
}

# HTML page
HTML = """
<!doctype html>
<title>Remote Melodic Layer</title>
<h2>Remote-Controlled Melodic Layer</h2>
<form method="post">
    {% for note in melodies %}
        <button name="note" value="{{ note }}">{{ note }}</button>
    {% endfor %}
</form>
<p>{{ message }}</p>
"""

@app.route('/', methods=['GET', 'POST'])
def home():
    message = "Click a button to play a note"
    if request.method == 'POST':
        note = request.form['note']
        if note in melodies:
            pygame.mixer.music.load(melodies[note])
            pygame.mixer.music.play()
            message = f"Playing {note}"
    return render_template_string(HTML, melodies=melodies.keys(), message=message)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
