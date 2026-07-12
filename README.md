# Final Project

**Project name: Final Project**

This is the Final Project for the IBM/Coursera "Python Project for AI Application Development" course. It implements an emotion detection application using the Watson NLP EmotionPredict library, packaged as `EmotionDetection` and deployed with Flask.

## Project name

Final Project

## Project structure

- `EmotionDetection/__init__.py` - package entry point that imports the application module.
- - `EmotionDetection/emotion_detection.py` - contains the `emotion_detector(text_to_analyze)` function.
  - - `server.py` - Flask app with `/` and `/emotionDetector` routes.
    - - `test_emotion_detection.py` - unit tests for dominant emotion detection.
      - - `templates/index.html` - simple form for text submission.
       
        - ## Requirements
       
        - - Python 3.8+
          - - Flask
           
            - ## Installation
           
            - python -m pip install Flask
           
            - ## Running the app
           
            - cd final_project
            - python server.py
           
            - Then open http://localhost:5000/ in a browser.
           
            - ## Running tests
           
            - cd final_project
            - python -m unittest test_emotion_detection.py
           
            - ## Notes
           
            - The application sends a POST request to the Watson EmotionPredict endpoint using the header `grpc-metadata-mm-model-id: emotion_aggregated-workflow_lang_en_stock`. The `emotion_detector` function returns anger, disgust, fear, joy, sadness, and dominant_emotion. If the input is blank or a 400 response occurs, all returned values are None.
            - 
