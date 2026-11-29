import numpy as np
import tensorflow as tf
from PIL import Image

IMAGE_SIZE = (224, 224)

def preprocess_image(image: Image.Image):
    # Convert image to RGB
    image = image.convert("RGB")

    # Convert to NumPy array (uint8)
    image_array = np.array(image, dtype=np.uint8)

    # Resize using the same TensorFlow operation as training
    image_tensor = tf.image.resize(image_array, IMAGE_SIZE)

    # Match training: clip values and cast to uint8
    image_tensor = tf.cast(
        tf.clip_by_value(image_tensor, 0, 255),
        tf.uint8
    )

    # Convert to float32 and add batch dimension
    image_tensor = tf.cast(image_tensor, tf.float32)
    image_tensor = tf.expand_dims(image_tensor, axis=0)

    return image_tensor