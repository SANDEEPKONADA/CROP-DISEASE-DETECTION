from flask import Flask, request, jsonify, session, send_from_directory, redirect, url_for
from flask_cors import CORS
import tensorflow as tf
from tensorflow.keras.preprocessing import image
import numpy as np
import io
import os
import auth

app = Flask(__name__, static_folder='../frontend', static_url_path='', template_folder='../frontend')
CORS(app)
app.secret_key = 'your_secret_key_here'  # Replace with a secure key

# Register auth blueprint
app.register_blueprint(auth.auth_bp)

# Load model
import os
from tensorflow.keras.models import load_model

# Dynamically resolve the correct path to the model
model_path = os.path.join(os.path.dirname(__file__), '..', 'models', 'crop_defect_model.h5')

try:
    model = load_model(model_path)
    print(f"✅ Model loaded successfully from: {model_path}")
except Exception as e:
    print(f"❌ Error loading model from {model_path}: {e}")


# Class labels (update if needed)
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

# Preprocessing function
def preprocess_image(file_stream):
    try:
        img = image.load_img(io.BytesIO(file_stream.read()), target_size=(224, 224))
        img_array = image.img_to_array(img)
        img_array = np.expand_dims(img_array, axis=0)
        img_array /= 255.0
        return img_array
    except Exception as e:
        raise ValueError(f"Error preprocessing image: {e}")

# Prediction route
@app.route('/predict', methods=['POST'])
def predict():
    if 'username' not in session:
        return jsonify({'error': 'Unauthorized'}), 401

    if 'file' not in request.files:
        return jsonify({'error': 'No file uploaded'}), 400

    file = request.files['file']
    try:
        if model is None:
            return jsonify({'error': 'Model not loaded'}), 500

        img_array = preprocess_image(file)
        predictions = model.predict(img_array)
        predicted_class = class_labels[np.argmax(predictions[0])]
        confidence = float(np.max(predictions[0]))
        return jsonify({'prediction': predicted_class, 'confidence': confidence}), 200
    except ValueError as ve:
        return jsonify({'error': str(ve)}), 400
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# Serve index.html by default
@app.route('/')
def serve_index():
    return redirect(url_for('serve_static', filename='index.html'))

# Serve static files like dashboard.html, script.js, etc.
@app.route('/<path:filename>')
def serve_static(filename):
    try:
        return send_from_directory('frontend', filename)
    except Exception as e:
        return jsonify({'error': f"File not found: {filename}"}), 404

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=8080)