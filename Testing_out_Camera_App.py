# Import kivy dependencies first
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.lang import Builder
from kivy.uix.screenmanager import ScreenManager, Screen


# Import kivy UX components
from kivy.uix.image import Image
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.spinner import Spinner
from kivy.uix.floatlayout import FloatLayout

# Import other kivy stuff
from kivy.clock import Clock
from kivy.graphics.texture import Texture
from kivy.logger import Logger

# Import other dependencies ( insert all of the library you have to create a detection)
import mediapipe as mp
from mediapipe.framework.formats import landmark_pb2
import cv2
import numpy as np
from matplotlib import pyplot as plt
import os
import csv
import pandas as pd
import pickle
from ultralytics import YOLO
import math

# Initialize MediaPipe FaceMesh, FaceDetection, Hands, and Pose, Holistic
mp_face_mesh = mp.solutions.face_mesh
mp_face_detection = mp.solutions.face_detection
mp_pose = mp.solutions.pose
face_mesh = mp_face_mesh.FaceMesh()
face_detection = mp_face_detection.FaceDetection(min_detection_confidence=0.2)
pose = mp_pose.Pose()

mp_hands = mp.solutions.hands # Initizaling Left and Right hand model
mp_drawing = mp.solutions.drawing_utils
mp_drawing_styles = mp.solutions.drawing_styles
mp_holistic = mp.solutions.holistic # Full AI body detection body model


# Import kivy dependencies first
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.lang import Builder
from kivy.uix.screenmanager import ScreenManager, Screen


# Import kivy UX components
from kivy.uix.image import Image
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.spinner import Spinner
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.textinput import TextInput
from kivy.core.window import Window
from kivy.uix.screenmanager import ScreenManager, Screen, FadeTransition, SlideTransition


class Transition_Between_Pages(ScreenManager):
    def __init__(self, **kwargs):
        super(Transition_Between_Pages, self).__init__(**kwargs)


class FirstPage(Screen):
    def __init__(self, **kwargs):
        super(FirstPage, self).__init__(**kwargs)
        # Add items to layout

        self.web_cam = Image(size_hint=(0.8, .8), pos_hint={"x": 0.3, "y": 0.2}, size=(40, 40))
        self.capture = cv2.VideoCapture(0)
        # Setup video capture device
        self.add_widget(self.web_cam)
        #Clock.schedule_interval(self.Default_setting, 1.0 / 33.0)


        self.button = Button(text="Left_Hand_Gesture", size_hint=(.2, .1), pos_hint = {"x":0.0, "y":0.0})

        self.button_1 = Button(text="Facial, Mood and Age Detection", size_hint=(.3, .1), pos_hint = {"x":0.2, "y":0.0})

        self.button_2 = Button(text="Full Ai detection", size_hint=(.2, .1), pos_hint = {"x":0.5, "y":0.0})

        self.button_3 = Button(text="Object Detection", size_hint=(0.3, 0.1), pos_hint = {"x":0.7, "y":0.0})

        self.add_widget(self.button)
        self.button.bind(on_press=self.screen_transition_to_Left_Hand_Gesture)
        self.add_widget(self.button_1)
        self.button_1.bind(on_press=self.screen_transition_to_Facial_Mood_and_Age_Detection)
        self.add_widget(self.button_2)
        self.button_2.bind(on_press=self.screen_transition_to_Full_Ai_detection)
        self.add_widget(self.button_3)
        self.button_3.bind(on_press=self.screen_transition_to_Object_Detection)


    def screen_transition_to_Left_Hand_Gesture(self, *args):
        self.manager.current = 'Left Hand Gesture Page'

    def screen_transition_to_Facial_Mood_and_Age_Detection(self, *args):
        self.manager.current = 'Facial Mood and Age Detection Page'

    def screen_transition_to_Full_Ai_detection(self, *args):
        self.manager.current = 'Full Ai detection Page'

    def screen_transition_to_Object_Detection(self, *args):
        self.manager.current = 'Objection Detection Page'

    def Default_setting(self, *args):
        #Read frame from opencv
        ret, frame = self.capture.read()


        # Flip horizontal and convert image to texture
        if ret:
            buf = cv2.flip(frame, 0).tostring()
            img_texture = Texture.create(size=(frame.shape[1], frame.shape[0]), colorfmt='bgr')
            img_texture.blit_buffer(buf, colorfmt='bgr', bufferfmt='ubyte')
            self.web_cam.texture = img_texture





class Left_Hand_Gesture_Page(Screen):
    def __init__(self, **kwargs):
        super(Left_Hand_Gesture_Page, self).__init__(**kwargs)
        self.web_cam_2 = Image(size_hint=(0.8, .8), pos_hint={"x": 0.3, "y": 0.3}, size=(40, 40))
        self.capture_1 = cv2.VideoCapture(1)
        self.add_widget(self.web_cam_2)

        # Load the detection model
        # Left hand Gesture
        with open('Left_Hand_Gesture_Language.pkl', 'rb') as f:
            Left_Hand_Gesture_model = pickle.load(f)

        self.Left_hand_model = Left_Hand_Gesture_model

        # Setup video capture device
        self.capture_1 = cv2.VideoCapture(0)
        #this line of code require fixing
        Clock.schedule_interval(self.Left_Hand_Gesture, 1.0 / 33.0)

        self.button = Button(text="Go Back", size_hint=(.2, .1), pos_hint={"x": 0.0, "y": 0.0})
        self.add_widget(self.button)
        self.button.bind(on_press=self.screen_transition_to_First_Page)

    def screen_transition_to_First_Page(self, *args):
        self.manager.current = 'First_Page'

    def Left_Hand_Gesture(self, dt):
        Camera_Web_Server = self.capture_1  # Intialized the PC's Camera
        with mp_holistic.Holistic(min_detection_confidence=0.5, min_tracking_confidence=0.5) as holistic:

            ret_1, frame_1 = Camera_Web_Server.read()


            # BGR 2 RGB
            image = cv2.cvtColor(frame_1, cv2.COLOR_BGR2RGB)

            # Flip on horizontal
            image = cv2.flip(image, 1)

            # Set flag
            image.flags.writeable = False

            # Detections
            results = holistic.process(image)

            # Set flag to true
            image.flags.writeable = True

            # RGB 2 BGR
            image = cv2.cvtColor(image, cv2.COLOR_RGB2BGR)

            # Detections
            print(results)

            # 2. Right hand
            # mp_drawing.draw_landmarks(image, results.right_hand_landmarks, mp_holistic.HAND_CONNECTIONS,
            # mp_drawing.DrawingSpec(color=(80,22,10), thickness=2, circle_radius=4),
            # mp_drawing.DrawingSpec(color=(80,44,121), thickness=2, circle_radius=2)
            # )

            # 3. Left Hand
            mp_drawing.draw_landmarks(image, results.left_hand_landmarks, mp_holistic.HAND_CONNECTIONS,
                                      mp_drawing.DrawingSpec(color=(121, 22, 76), thickness=2, circle_radius=4),
                                      mp_drawing.DrawingSpec(color=(121, 44, 250), thickness=2, circle_radius=2)
                                      )
            # Export coordinates
            try:
                # Extract left hand landmarks
                Left_Hand = results.left_hand_landmarks.landmark
                Left_Hand_row = list(np.array(
                    [[landmark.x, landmark.y, landmark.z, landmark.visibility] for landmark in Left_Hand]).flatten())

                # Extract right hand landmarks
                # Right_Hand = results.right_hand_landmarks.landmark
                # Right_Hand_row = list(np.array([[landmark.x, landmark.y, landmark.z, landmark.visibility] for landmark in Right_Hand]).flatten())

                # Concate rows
                row = Left_Hand_row

                # Make Detections
                X = pd.DataFrame([row])

                Left_Hand_Gesture_Language_class = self.Left_hand_model.predict(X)[0]

                Left_Hand_Gesture_Language_probability = self.Left_hand_model.predict_proba(X)[0]

                print(Left_Hand_Gesture_Language_class, Left_Hand_Gesture_Language_probability)

                # Show Result of the output of Hand Gesture coming from the left wrist
                Left_Wrist = tuple(np.multiply(
                    np.array(
                        (results.left_hand_landmarks.landmark[mp_holistic.HandLandmark.PINKY_MCP].x,
                         results.left_hand_landmarks.landmark[mp_holistic.HandLandmark.PINKY_MCP].y))
                    , [640, 480]).astype(int))

                cv2.rectangle(image,
                              (Left_Wrist[0], Left_Wrist[1] + 5),
                              (Left_Wrist[0] + len(Left_Hand_Gesture_Language_class) * 20, Left_Wrist[1] - 30),
                              (245, 117, 16), -1)
                cv2.putText(image, Left_Hand_Gesture_Language_class, Left_Wrist,
                            cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2, cv2.LINE_AA)

                # Get status box
                # cv2.rectangle(image, (0,0), (250, 60), (245, 117, 16), -1)

                # Display Class
                # cv2.putText(image, 'CLASS'
                # , (95,12), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 0), 1, cv2.LINE_AA)
                # cv2.putText(image, Left_Hand_language_class.split(' ')[0]
                # , (90,40), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2, cv2.LINE_AA)

                # Display Probability
                # cv2.putText(image, 'PROB'
                # , (15,12), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 0), 1, cv2.LINE_AA)
                # cv2.putText(image, str(round(Left_Hand_probability[np.argmax(Left_Hand_probability)],2))
                # , (10,40), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2, cv2.LINE_AA)

            except:
                pass

            # Flip horizontal and convert image to texture
            if ret_1 == True:
                buff = cv2.flip(image, 0).tostring()
                img_texture_1 = Texture.create(size=(frame_1.shape[1], frame_1.shape[0]), colorfmt='bgr')
                img_texture_1.blit_buffer(buff, colorfmt='bgr', bufferfmt='ubyte')
                self.web_cam_2.texture = img_texture_1

class Facial_Mood_and_Age_Detection_Page(Screen):
    def __init__(self, **kwargs):
        super(Facial_Mood_and_Age_Detection_Page, self).__init__(**kwargs)
        self.web_cam_2 = Image(size_hint=(0.8, .8), pos_hint={"x": 0.3, "y": 0.3}, size=(40, 40))
        self.capture_1 = cv2.VideoCapture(1)
        self.add_widget(self.web_cam_2)
        # Facial,Age, and Mood Detection Model

        # Setup video capture device
        self.capture_2 = cv2.VideoCapture(2)
        #this line of code require fixing
        #Clock.schedule_interval(self.Facial_Mood_and_Age_Detection, 1.0 / 33.0)

        self.button = Button(text="Go Back", size_hint=(.2, .1), pos_hint={"x": 0.0, "y": 0.0})
        self.add_widget(self.button)
        self.button.bind(on_press=self.screen_transition_to_First_Page)

    def screen_transition_to_First_Page(self, *args):
        self.manager.current = 'First_Page'

    def Facial_Mood_and_Age_Detection(self, dt):
        Camera_Web_Server = self.capture_2  # Intialized the PC's Camera
        with mp_hands.Hands(min_detection_confidence=0.5, min_tracking_confidence=0.5) as hands:

            ret_2, frame_2 = Camera_Web_Server.read()
            # Convert the image to RGB
            rgb_frame = cv2.cvtColor(frame_2, cv2.COLOR_BGR2RGB)

            # Perform face detection
            detection_results = face_detection.process(rgb_frame)

            if detection_results.detections:
                for detection in detection_results.detections:
                    bboxC = detection.location_data.relative_bounding_box
                    ih, iw, _ = frame_2.shape
                    bbox = int(bboxC.xmin * iw), int(bboxC.ymin * ih), int(bboxC.width * iw), int(bboxC.height * ih)

                    # Extract face landmarks
                    landmarks = face_mesh.process(rgb_frame).multi_face_landmarks

                    if landmarks:
                        # Draw landmarks on the face
                        mp.solutions.drawing_utils.draw_landmarks(
                            frame_2, landmarks[0], mp_face_mesh.FACEMESH_TESSELATION,
                            mp.solutions.drawing_utils.DrawingSpec(color=(0, 255, 0), thickness=1, circle_radius=1),
                            mp.solutions.drawing_utils.DrawingSpec(color=(0, 0, 255), thickness=1, circle_radius=1)
                        )

                        # Display mood, age, and gender predictions
                        mood = "Happy"  # Replace with your mood prediction logic
                        age = "25"  # Replace with your age prediction logic
                        gender = "Male"  # Replace with your gender prediction logic

                        cv2.putText(frame_2, f"Mood: {mood}", (bbox[0], bbox[1] - 20), cv2.FONT_HERSHEY_SIMPLEX, 0.5,
                                    (255, 255, 255), 2)
                        cv2.putText(frame_2, f"Age: {age}", (bbox[0], bbox[1] - 40), cv2.FONT_HERSHEY_SIMPLEX, 0.5,
                                    (255, 255, 255), 2)
                        cv2.putText(frame_2, f"Gender: {gender}", (bbox[0], bbox[1] - 60), cv2.FONT_HERSHEY_SIMPLEX, 0.5,
                                    (255, 255, 255), 2)

                        # Add labels for facial features
                        features = {
                            'Nose': 3,
                            'Left Eye': 159,
                            'Right Eye': 386,
                            'Left Ear': 234,
                            'Right Ear': 454,
                            'Mouth (Top)': 78,
                            'Mouth (Bottom)': 308,
                        }

                        for feature, landmark_id in features.items():
                            x, y = int(landmarks[0].landmark[landmark_id].x * iw), int(
                                landmarks[0].landmark[landmark_id].y * ih)
                            cv2.putText(frame_2, feature, (x, y), cv2.FONT_HERSHEY_SIMPLEX, 0.3, (255, 255, 255), 1)

                    # Draw bounding box around the face
                    cv2.rectangle(frame_2, bbox, (255, 0, 255), 2)

            # Perform hand detection
            hand_results = hands.process(rgb_frame)

            if hand_results.multi_hand_landmarks:
                for landmarks in hand_results.multi_hand_landmarks:
                    mp.solutions.drawing_utils.draw_landmarks(
                        frame_2, landmarks, mp_hands.HAND_CONNECTIONS,
                        mp.solutions.drawing_utils.DrawingSpec(color=(0, 255, 0), thickness=2, circle_radius=4),
                        mp.solutions.drawing_utils.DrawingSpec(color=(0, 0, 255), thickness=2, circle_radius=2)
                    )

            # Perform pose detection
            pose_results = pose.process(rgb_frame)

            if pose_results.pose_landmarks:
                mp.solutions.drawing_utils.draw_landmarks(
                    frame_2, pose_results.pose_landmarks, mp_pose.POSE_CONNECTIONS,
                    mp.solutions.drawing_utils.DrawingSpec(color=(0, 255, 0), thickness=2, circle_radius=4),
                    mp.solutions.drawing_utils.DrawingSpec(color=(0, 0, 255), thickness=2, circle_radius=2)
                )


        # Flip horizontal and convert image to texture
            if ret_2 == True:
                buff = cv2.flip(frame_2, 0).tostring()
                img_texture_1 = Texture.create(size=(frame_2.shape[1], frame_2.shape[0]), colorfmt='bgr')
                img_texture_1.blit_buffer(buff, colorfmt='bgr', bufferfmt='ubyte')
                self.web_cam_2.texture = img_texture_1
class Full_Ai_detection_Page(Screen):
    def __init__(self, **kwargs):
        super(Full_Ai_detection_Page, self).__init__(**kwargs)
        self.web_cam_3 = Image(size_hint=(0.8, .8), pos_hint={"x": 0.3, "y": 0.3}, size=(40, 40))
        self.capture_3 = cv2.VideoCapture(1)
        self.add_widget(self.web_cam_3)

        # Load the detection model
        # Full Ai Detection Model

        with open('body_expression_language.pkl', 'rb') as f:
            Body_Expression = pickle.load(f)

        self.Full_Ai_Detection = Body_Expression

        # Setup video capture device
        self.capture_3 = cv2.VideoCapture(0)
        # this line of code require fixing
        #Clock.schedule_interval(self.Full_AI_Detection_Web_Cam, 1.0 / 33.0)


        self.button = Button(text="Go Back", size_hint=(.2, .1), pos_hint={"x": 0.0, "y": 0.0})
        self.add_widget(self.button)
        self.button.bind(on_press=self.screen_transition_to_First_Page)

    def screen_transition_to_First_Page(self, *args):
        self.manager.current = 'First_Page'

    def Full_AI_Detection_Web_Cam(self, dt):
        Camera_Web_Server = self.capture_3  # Intialized the PC's Camera

        # Initiate holistic model
        with mp_holistic.Holistic(min_detection_confidence=0.5, min_tracking_confidence=0.5) as holistic:

            ret_3, frame_3 = Camera_Web_Server.read()

            # Recolor Feed
            image = cv2.cvtColor(frame_3, cv2.COLOR_BGR2RGB)
            image.flags.writeable = False

            # Make Detections
            results = holistic.process(image)
            # print(results.face_landmarks)

            # face_landmarks, pose_landmarks, left_hand_landmarks, right_hand_landmarks

            # Recolor image back to BGR for rendering
            image.flags.writeable = True
            image = cv2.cvtColor(image, cv2.COLOR_RGB2BGR)

            # 1. Draw face landmarks
            mp_drawing.draw_landmarks(image, results.face_landmarks, mp_holistic.FACEMESH_CONTOURS,
                                      mp_drawing.DrawingSpec(color=(80, 110, 10), thickness=1, circle_radius=1),
                                      mp_drawing.DrawingSpec(color=(80, 256, 121), thickness=1, circle_radius=1)
                                      )

            # 2. Right hand
            mp_drawing.draw_landmarks(image, results.right_hand_landmarks, mp_holistic.HAND_CONNECTIONS,
                                      mp_drawing.DrawingSpec(color=(80, 22, 10), thickness=2, circle_radius=4),
                                      mp_drawing.DrawingSpec(color=(80, 44, 121), thickness=2, circle_radius=2)
                                      )

            # 3. Left Hand
            mp_drawing.draw_landmarks(image, results.left_hand_landmarks, mp_holistic.HAND_CONNECTIONS,
                                      mp_drawing.DrawingSpec(color=(121, 22, 76), thickness=2, circle_radius=4),
                                      mp_drawing.DrawingSpec(color=(121, 44, 250), thickness=2, circle_radius=2)
                                      )

            # 4. Pose Detections
            mp_drawing.draw_landmarks(image, results.pose_landmarks, mp_holistic.POSE_CONNECTIONS,
                                      mp_drawing.DrawingSpec(color=(245, 117, 66), thickness=2,
                                                             circle_radius=4),
                                      mp_drawing.DrawingSpec(color=(245, 66, 230), thickness=2, circle_radius=2)
                                      )
            # Export coordinates
            try:
                # Extract Pose landmarks
                pose = results.pose_landmarks.landmark
                pose_row = list(np.array(
                    [[landmark.x, landmark.y, landmark.z, landmark.visibility] for landmark in pose]).flatten())

                # Extract Face landmarks
                face = results.face_landmarks.landmark
                face_row = list(np.array(
                    [[landmark.x, landmark.y, landmark.z, landmark.visibility] for landmark in face]).flatten())

                # Concate rows
                row = pose_row + face_row

                #             # Append class name
                #             row.insert(0, class_name)

                #             # Export to CSV
                #             with open('coords.csv', mode='a', newline='') as f:
                #                 csv_writer = csv.writer(f, delimiter=',', quotechar='"', quoting=csv.QUOTE_MINIMAL)
                #                 csv_writer.writerow(row)

                # Make Detections
                X = pd.DataFrame([row])
                body_language_class = self.Full_Ai_Detection.predict(X)[0]
                body_language_prob = self.Full_Ai_Detection.predict_proba(X)[0]
                print(body_language_class, body_language_prob)

                # Grab ear coords
                coords = tuple(np.multiply(
                    np.array(
                        (results.pose_landmarks.landmark[mp_holistic.PoseLandmark.LEFT_EAR].x,
                         results.pose_landmarks.landmark[mp_holistic.PoseLandmark.LEFT_EAR].y))
                    , [640, 480]).astype(int))

                cv2.rectangle(image,
                              (coords[0], coords[1] + 5),
                              (coords[0] + len(body_language_class) * 20, coords[1] - 30),
                              (245, 117, 16), -1)
                cv2.putText(image, body_language_class, coords,
                            cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2, cv2.LINE_AA)

                # Get status box
                cv2.rectangle(image, (0, 0), (250, 60), (245, 117, 16), -1)

                # Display Class
                cv2.putText(image, 'CLASS'
                            , (95, 12), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 0), 1, cv2.LINE_AA)
                cv2.putText(image, body_language_class.split(' ')[0]
                            , (90, 40), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2, cv2.LINE_AA)

                # Display Probability
                cv2.putText(image, 'PROB'
                            , (15, 12), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 0), 1, cv2.LINE_AA)
                cv2.putText(image, str(round(body_language_prob[np.argmax(body_language_prob)], 2))
                            , (10, 40), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2, cv2.LINE_AA)

            except:
                pass


            # Flip horizontal and convert image to texture
            if ret_3 == True:
                buff = cv2.flip(image, 0).tostring()
                img_texture_1 = Texture.create(size=(frame_3.shape[1], frame_3.shape[0]), colorfmt='bgr')
                img_texture_1.blit_buffer(buff, colorfmt='bgr', bufferfmt='ubyte')
                self.web_cam_2.texture = img_texture_1


class Object_Detection_Page(Screen):
    def __init__(self, **kwargs):
        super(Object_Detection_Page, self).__init__(**kwargs)
        self.web_cam_4 = Image(size_hint=(0.8, .8), pos_hint={"x": 0.3, "y": 0.3}, size=(40, 40))
        self.capture_4 = cv2.VideoCapture(1)
        self.add_widget(self.web_cam_4

        # Setup video capture device

        # this line of code require fixing
        #Clock.schedule_interval(self.Object_Detection_Cam, 1.0 / 33.0)

        # Load the detection model


        # Objection Detection Model
        self.button = Button(text="Go Back", size_hint=(.2, .1), pos_hint={"x": 0.0, "y": 0.0})
        self.add_widget(self.button)
        self.button.bind(on_press=self.screen_transition_to_First_Page)

    def screen_transition_to_First_Page(self, *args):
        self.manager.current = 'First_Page'

    def Object_Detection_Cam(self, dt):

        Camera_Web_Server = self.capture_4  # Intialized the PC's Camera


        ret_4, frame_4 = Camera_Web_Server.read
        # Recolor Feed
        image = cv2.cvtColor(frame_4, cv2.COLOR_BGR2RGB)


        # model
        model = YOLO("best.pt")

        results = model(image, stream=True)

        # coordinates
        for r in results:
            boxes = r.boxes

            for box in boxes:
                # bounding box
                x1, y1, x2, y2 = box.xyxy[0]
                x1, y1, x2, y2 = int(x1), int(y1), int(x2), int(y2)  # convert to int values

                # put box in cam
                cv2.rectangle(frame_4, (x1, y1), (x2, y2), (255, 0, 255), 3)

                # confidence
                confidence = math.ceil((box.conf[0] * 100)) / 100
                print("Confidence --->", confidence)


                # object details
                org = [x1, y1]
                font = cv2.FONT_HERSHEY_SIMPLEX
                fontScale = 1
                color = (255, 0, 0)
                thickness = 2

        # Flip horizontal and convert image to texture
        if ret_4 == True:
            buff = cv2.flip(image, 0).tostring()
            img_texture_1 = Texture.create(size=(frame_4.shape[1], frame_4.shape[0]), colorfmt='bgr')
            img_texture_1.blit_buffer(buff, colorfmt='bgr', bufferfmt='ubyte')
            self.web_cam_2.texture = img_texture_1


class LoginWindow(Screen):
    def __init__(self, **kwargs):
        super(LoginWindow, self).__init__(**kwargs)
        self.add_widget(Label(text='AI Detection App', size_hint=(.8, .5), pos_hint={'x': .07, 'y': .7}))
        self.btn2 = Button(text='Start', size_hint=(.4, .2), pos_hint={'x': .3, 'y': .2})
        self.add_widget(self.btn2)
        self.btn2.bind(on_press=self.screen_transition_to_First_Page)

    def screen_transition_to_First_Page(self, *args):
        self.manager.current = 'First_Page'




# Build app and layout
class CamApp(App):

    def build(self):

        # Main layout components
        Transition_Between_Pages = ScreenManager(transition=FadeTransition())
        Transition_Between_Pages.add_widget(LoginWindow(name='Second Page'))
        Transition_Between_Pages.add_widget(FirstPage(name='First_Page'))
        Transition_Between_Pages.add_widget(Left_Hand_Gesture_Page(name='Left Hand Gesture Page'))
        Transition_Between_Pages.add_widget(Facial_Mood_and_Age_Detection_Page(name='Facial Mood and Age Detection Page'))
        Transition_Between_Pages.add_widget(Full_Ai_detection_Page(name='Full Ai detection Page'))
        Transition_Between_Pages.add_widget(Object_Detection_Page(name='Objection Detection Page'))

        return Transition_Between_Pages








if __name__ == '__main__':
    CamApp().run()
