from inference_sdk import InferenceHTTPClient
from PIL import Image





CLIENT = InferenceHTTPClient(
    api_url="https://serverless.roboflow.com",
    api_key="vAMN5UDZ8hvVT2IKU6Xg"
)




def classify_image(image_path):
    """ 
    Classifies an image using the Roboflow hosted model.
    """
    # Open the image
    img = Image.open(image_path)

    # Perform inference
    result = CLIENT.infer(img, model_id="waste-classification-uwqfy/1")

    # Return the predictions
    return result
