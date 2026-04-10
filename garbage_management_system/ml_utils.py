import os
import numpy as np
import keras
from PIL import Image

# Load the model globally so it's not loaded on every request
MODEL_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'garbage_model.h5')
# Categories based on the dataset folders alphabetically
CATEGORIES = ['openDumping', 'overflowingBins', 'potholes']

model = None
try:
    model = keras.models.load_model(MODEL_PATH, compile=False)
except Exception as e:
    print(f"Failed to load ML model: {e}")

def predict_image_category(image_path):
    if model is None:
        return "Uncategorized - ML Error"
    
    try:
        # Load and preprocess image
        image = Image.open(image_path).convert('RGB')
        image = image.resize((224, 224))
        image_array = np.array(image) / 255.0
        # Expand dims to represent batch size of 1
        image_batch = np.expand_dims(image_array, axis=0)

        # Predict
        predictions = model.predict(image_batch)
        predicted_class_index = np.argmax(predictions, axis=1)[0]
        
        return CATEGORIES[predicted_class_index]
    except Exception as e:
        print(f"Prediction Error: {e}")
        return "Uncategorized"
