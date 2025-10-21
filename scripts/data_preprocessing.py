import os
import numpy as np
from tensorflow.keras.preprocessing.image import ImageDataGenerator

def prepare_data(data_dir, img_height=224, img_width=224, batch_size=32, test_size=0.2, random_state=42):
    """
    Prepare train and validation data generators from the dataset directory.
    Assumes data_dir has subdirectories for each class.
    """
    train_datagen = ImageDataGenerator(
        rescale=1./255,
        rotation_range=20,
        zoom_range=0.15,
        width_shift_range=0.2,
        height_shift_range=0.2,
        shear_range=0.15,
        horizontal_flip=True,
        fill_mode="nearest",
        validation_split=test_size
    )

    val_datagen = ImageDataGenerator(
        rescale=1./255,
        validation_split=test_size
    )

    train_generator = train_datagen.flow_from_directory(
        data_dir,
        target_size=(img_height, img_width),
        batch_size=batch_size,
        class_mode='sparse',
        subset='training',
        shuffle=True,
        seed=random_state
    )

    validation_generator = val_datagen.flow_from_directory(
        data_dir,
        target_size=(img_height, img_width),
        batch_size=batch_size,
        class_mode='sparse',
        subset='validation',
        shuffle=False,
        seed=random_state
    )

    return train_generator, validation_generator

if __name__ == "__main__":
    data_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'PlantVillage')
    train_gen, val_gen = prepare_data(data_dir)
    print("Data generators created successfully.")
