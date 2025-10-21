import os
import tensorflow as tf
from data_preprocessing import prepare_data

def evaluate_model(data_dir, model_path='../models/crop_defect_model.h5'):
    _, val_gen = prepare_data(data_dir)
    import os
    model_path = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'models', 'crop_defect_model.h5'))
    model = tf.keras.models.load_model(model_path)
    loss, accuracy = model.evaluate(val_gen)
    print(f"Validation Loss: {loss:.4f}")
    print(f"Validation Accuracy: {accuracy:.4f}")

if __name__ == "__main__":
    data_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'PlantVillage')
    model_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'models', 'crop_defect_model.h5')
    evaluate_model(data_dir, model_path)
