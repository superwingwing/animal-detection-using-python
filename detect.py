from inference_sdk import InferenceHTTPClient
import os

client = InferenceHTTPClient(
    api_url="https://detect.roboflow.com",
    api_key="SJ4j9Eu5M5D6si7KkV3n"
)

def run_detection(image_path):
    result = client.infer(image_path, model_id="animal-detection-mpeja/7")  # Replace with your correct model ID
    predictions = result.get("predictions", [])

    if predictions:
        top_prediction = predictions[0]  # Just take the first detected object
        label = top_prediction["class"]
        confidence = top_prediction["confidence"]
        return label, confidence, result
    else:
        return None, None, result
