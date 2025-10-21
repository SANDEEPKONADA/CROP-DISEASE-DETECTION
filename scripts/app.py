from flask import Flask, request, jsonify, send_from_directory, redirect, url_for, session
from flask_cors import CORS
import tensorflow as tf
from tensorflow.keras.preprocessing import image
import numpy as np
import io
import os

app = Flask(__name__, static_folder=os.path.join(os.path.dirname(__file__), '../frontend'))
CORS(app)

# Secret key for sessions
app.secret_key = "supersecretkey123"

# Load the trained model
model_path = os.path.join(os.path.dirname(__file__), '../models/crop_defect_model.h5')
try:
    model = tf.keras.models.load_model(model_path)
    print(f"✅ Model loaded successfully from: {model_path}")
except Exception as e:
    print(f"❌ Error loading model: {e}")
    model = None

# Define class labels (update as per your model's classes)
class_labels = [
    'Pepper__bell___Bacterial_spot',
    'Pepper__bell___healthy',
    'Potato___Early_blight',
    'Potato___Late_blight',
    'Potato___healthy',
    'Tomato__Bacterial_spot',
    'Tomato__Early_blight',
    'Tomato__Late_blight',
    'Tomato__Leaf_Mold',
    'Tomato__Septoria_leaf_spot',
    'Tomato__Spider_mites_Two_spotted_spider_mite',
    'Tomato__Target_Spot',
    'Tomato__Tomato_mosaic_virus',
    'Tomato__Tomato_YellowLeaf__Curl_Virus',
    'wheat crop disease',
    'Crop___Disease',
]

# --- USER AUTH (temporary in-memory store) ---
users = {}

@app.route('/register', methods=['POST'])
def register():
    data = request.get_json()
    username = data.get("username")
    password = data.get("password")

    if not username or not password:
        return jsonify({"error": "Username and password required"}), 400
    if username in users:
        return jsonify({"error": "User already exists"}), 400

    users[username] = {
        "password": password,
        "full_name": data.get("full_name", ""),
        "email": data.get("email", "")
    }
    return jsonify({"message": "User registered successfully"}), 201


@app.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    username = data.get("username")
    password = data.get("password")

    if username not in users or users[username]["password"] != password:
        return jsonify({"error": "Invalid username or password"}), 401

    session["username"] = username
    return jsonify({"message": "Login successful"}), 200


@app.route('/logout', methods=['POST'])
def logout():
    session.pop("username", None)
    return jsonify({"message": "Logged out successfully"}), 200


# --- IMAGE PREDICTION ---
def preprocess_image(file_stream):
    try:
        img = image.load_img(io.BytesIO(file_stream.read()), target_size=(224, 224))
        img_array = image.img_to_array(img)
        img_array = np.expand_dims(img_array, axis=0)
        img_array /= 255.0
        return img_array
    except Exception as e:
        raise ValueError(f"Error preprocessing image: {e}")


@app.route('/predict', methods=['POST'])
def predict():
    if "file" not in request.files:
        return jsonify({"error": "No file uploaded"}), 400

    file = request.files["file"]
    try:
        if model is None:
            return jsonify({"error": "Model not loaded"}), 500

        img_array = preprocess_image(file)
        predictions = model.predict(img_array)
        predicted_class = class_labels[np.argmax(predictions[0])]
        confidence = float(np.max(predictions[0]))
        return jsonify({"prediction": predicted_class, "confidence": confidence}), 200
    except ValueError as ve:
        return jsonify({"error": str(ve)}), 400
    except Exception as e:
        return jsonify({"error": str(e)}), 500


# --- FRONTEND ROUTES ---
@app.route('/')
def serve_index():
    return redirect(url_for('serve_static', filename='index.html'))

@app.route('/dashboard.html')
def serve_dashboard():
    return send_from_directory(os.path.join(os.path.dirname(__file__), '../frontend'), 'dashboard.html')

@app.route('/<path:filename>')
def serve_static(filename):
    try:
        return send_from_directory(os.path.join(os.path.dirname(__file__), '../frontend'), filename)
    except FileNotFoundError:
        return jsonify({"error": f"File '{filename}' not found"}), 404
    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    # Run backend on port 8080 (so frontend & backend match)
    app.run(debug=True, host="0.0.0.0", port=8080)
