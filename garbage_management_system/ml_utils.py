import os
import re
import numpy as np
import keras
import google.generativeai as genai
import PIL.Image
import pillow_avif
from pillow_heif import register_heif_opener
register_heif_opener()
from dotenv import load_dotenv

# Load env variables from .env
load_dotenv()
api_key = os.getenv('GOOGLE_API_KEY')
if api_key:
    genai.configure(api_key=api_key)

# 1. Initialize Gemini
try:
    gemini_model = genai.GenerativeModel('gemini-2.5-flash')
except Exception as e:
    gemini_model = None
    print(f"Failed to initialize Gemini: {e}")

# 2. Initialize Local Keras Model
MODEL_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'garbage_model.h5')
try:
    local_model = keras.models.load_model(MODEL_PATH, compile=False)
except Exception as e:
    local_model = None
    print(f"Failed to initialize Local Model: {e}")

CATEGORIES = ["openDumping", "overflowingBins", "potholes", "other"]

def predict_local_category(image_path):
    if local_model is None:
        return "Uncategorized - Local Model Error"
    try:
        img = PIL.Image.open(image_path).convert('RGB').resize((224, 224))
        img_array = np.array(img)
        img_array = np.expand_dims(img_array, axis=0) # Add batch dimension
        
        preds = local_model.predict(img_array)
        class_idx = np.argmax(preds[0])
        return CATEGORIES[class_idx]
    except Exception as e:
        print(f"Local Model Prediction Error: {e}")
        return "Uncategorized - Image Error"

def check_garbage_severity(image_path):
    # Step 1: Use local model for Category
    local_category = predict_local_category(image_path)

    # Step 2: Use Gemini for Severity & Reason
    if not api_key or gemini_model is None:
        return {
            'category': local_category,
            'severity': 0,
            'reason': 'API Key not loaded or Gemini initialization failed.'
        }
    
    try:
        img = PIL.Image.open(image_path)
        
        prompt = f"""
        This image has been classified by our local system as: "{local_category}".
        Analyze this image based on it being {local_category}.
        1. Rate the severity of the problem from 1 to 5:
           - 1: Minor (barely an issue)
           - 3: Moderate (noticeable problem)
           - 5: Critical (severe hazard, major issue)
        2. Provide a 1-sentence explanation of why it received this rating.
        
        Return the output exactly in this format with no asterisks or markdown around the labels:
        Severity: [1-5]
        Reason: [Explanation]
        """
        
        response = gemini_model.generate_content([prompt, img])
        text = response.text
        
        severity = 0
        reason = "No reason provided."
        
        # Using regex to extract values safely
        sev_match = re.search(r'Severity:\s*(\d+)', text, re.IGNORECASE)
        res_match = re.search(r'Reason:\s*(.*)', text, re.IGNORECASE)
        
        if sev_match:
            severity = int(sev_match.group(1).strip())
        if res_match:
            reason = res_match.group(1).strip()
            
        return {
            'category': local_category,
            'severity': severity,
            'reason': reason
        }
    except Exception as e:
        print(f"Gemini API Error: {e}")
        return {
            'category': local_category,
            'severity': 0,
            'reason': f"GenAI error: {str(e)}"
        }
