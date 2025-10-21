import os
import sys
import numpy as np
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import image

def load_and_preprocess_image(img_path, target_size=(224, 224)):
    img = image.load_img(img_path, target_size=target_size)
    img_array = image.img_to_array(img)
    img_array = img_array / 255.0
    img_array = np.expand_dims(img_array, axis=0)
    return img_array

def predict_image(model_path, img_path):
    model = load_model(model_path)
    img_array = load_and_preprocess_image(img_path)
    prediction = model.predict(img_array)[0][0]
    if prediction > 0.5:
        print(f"The crop in the image '{img_path}' is predicted to be DEFECTIVE with confidence {prediction:.2f}")
    else:
        print(f"The crop in the image '{img_path}' is predicted to be HEALTHY with confidence {1-prediction:.2f}")

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python predict.py <image_path>")
        sys.exit(1)
    img_path = sys.argv[1]
    model_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'models', 'crop_defect_model.h5')
    predict_image(model_path, img_path)
