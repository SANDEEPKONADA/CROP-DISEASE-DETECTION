import os
import pytest
from scripts.data_preprocessing import prepare_data

def test_prepare_data():
    data_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'PlantVillage')
    train_gen, val_gen = prepare_data(data_dir, batch_size=2, test_size=0.5)
    assert train_gen is not None
    assert val_gen is not None
    assert train_gen.samples > 0
    assert val_gen.samples > 0
