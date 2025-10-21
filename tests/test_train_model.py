import os
import pytest
import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'scripts')))

from train_model import train_model

def test_train_model():
    data_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'PlantVillage')
    # Run training for 1 epoch to test functionality
    train_model(data_dir, epochs=1, batch_size=2)
    model_path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'models', 'crop_defect_model.h5')
    assert os.path.exists(model_path)
