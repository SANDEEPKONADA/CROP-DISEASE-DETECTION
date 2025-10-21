import os
import subprocess
import sys
import pytest
from scripts.predict import predict_image

def test_predict():
    script_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts', 'predict.py')
    sample_image_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'PlantVillage')
    # Find any image file in data directory for testing
    sample_image = None
    for root, dirs, files in os.walk(sample_image_dir):
        for file in files:
            if file.lower().endswith(('.png', '.jpg', '.jpeg')):
                sample_image = os.path.join(root, file)
                break
        if sample_image:
            break
    assert sample_image is not None, "No sample image found for prediction test"

    model_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'models', 'crop_defect_model.h5')
    assert os.path.exists(model_path), "Model file does not exist for prediction test"

    result = subprocess.run([sys.executable, script_path, sample_image], capture_output=True, text=True)
    assert result.returncode == 0
    assert "predicted to be" in result.stdout
