import requests
import json

def emotion_detector(text_to_analyse):
    url = 'https://sn-watson-emotion.labs.skills.network/v1/watson.runtime.nlp.v1/NlpService/EmotionPredict'
    myobj = { "raw_document": { "text": text_to_analyse } }
    headers = {"grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"}
    
    response = requests.post(url, json=myobj, headers=headers)
    
    # Convert response text to dictionary
    data = json.loads(response.text)
    
    # Extract emotions dictionary
    emotions = data['emotionPredictions'][0]['emotion']
    
    # Extract required emotions
    anger = emotions.get('anger', 0)
    disgust = emotions.get('disgust', 0)
    fear = emotions.get('fear', 0)
    joy = emotions.get('joy', 0)
    sadness = emotions.get('sadness', 0)
    
    # Find dominant emotion
    dominant_emotion = max(emotions, key=emotions.get)
    
    # Return the required output format
    return {
        'anger': anger,
        'disgust': disgust,
        'fear': fear,
        'joy': joy,
        'sadness': sadness,
        'dominant_emotion': dominant_emotion
    }

# Example usage
result = emotion_detector("I am so happy I am doing this.")
print(result)