from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/generate_profile', methods=['POST'])
def generate_profile():

    data = request.json

    name = data['name']
    bio = data['bio']
    image = data['image']

    return jsonify({
        "name": name,
        "bio": bio,
        "image": image
    })

if __name__ == '__main__':
    app.run(debug=True)