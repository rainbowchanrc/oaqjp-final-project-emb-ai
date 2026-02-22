import requests
import json

def emotion_detector(text_to_analyze):
    url = 'https://sn-watson-emotion.labs.skills.network/v1/watson.runtime.nlp.v1/NlpService/EmotionPredict'
    headers = {"grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"}
    myobj = {"raw_document": {"text": text_to_analyze}}
    response = requests.post(url, json=myobj, headers=headers)
    
    if response.status_code != 200:
        return {'error': f'API request failed with status {response.status_code}'}
    
    formatted_response = json.loads(response.text)
    # Extract emotions dict from the nested structure
    emotions = formatted_response['emotionPredictions'][0]['emotion']
    
    # Compute dominant emotion and its score
    dominant_emotion = max(emotions, key=emotions.get)
    score = emotions[dominant_emotion]
    
    # Build and return the result dict
    result = emotions.copy()  # Copy the emotions scores
    result['dominant_emotion'] = dominant_emotion
    result['score'] = score
    return result