import json
from pathlib import Path
import numpy as np
import tensorflow as tf

from tensorflow.keras.applications import efficientnet

BASE_DIR = Path(__file__).resolve().parent.parent

MODEL_PATH = BASE_DIR / "model" / "efficientnetb0_plant.keras"
CLASS_MAP_PATH = BASE_DIR / "model" / "class_labels.json"


model = tf.keras.models.load_model(MODEL_PATH)


with open(CLASS_MAP_PATH, "r") as file:
    class_labels = json.load(file)

print("EfficientNetB0 loaded successfully!")
print(f"Number of classes: {len(class_labels)}")


def predict_image(image_array):
    image_array = efficientnet.preprocess_input(image_array)

    predictions = model.predict(image_array, verbose=0)

    predicted_index = int(np.argmax(predictions[0]))

    if isinstance(class_labels, list):
        disease_name = class_labels[predicted_index]
    else:
        disease_name = class_labels[str(predicted_index)]

    confidence = float(predictions[0][predicted_index]) * 100

    return {
        "disease": disease_name,
        "confidence": round(confidence, 2)
    }