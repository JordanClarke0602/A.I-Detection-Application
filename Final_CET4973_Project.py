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
        Clock.schedule_interval(self.Default_setting, 1.0 / 33.0)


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
        #Clock.schedule_interval(self.Left_Hand_Gesture, 1.0 / 33.0)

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
        # Facial,Age, and Mood Detection Model

        self.button = Button(text="Go Back", size_hint=(.2, .1), pos_hint={"x": 0.0, "y": 0.0})
        self.add_widget(self.button)
        self.button.bind(on_press=self.screen_transition_to_First_Page)

    def screen_transition_to_First_Page(self, *args):
        self.manager.current = 'First_Page'

class Full_Ai_detection_Page(Screen):
    def __init__(self, **kwargs):
        super(Full_Ai_detection_Page, self).__init__(**kwargs)
        # Full Ai Detection Model

        self.button = Button(text="Go Back", size_hint=(.2, .1), pos_hint={"x": 0.0, "y": 0.0})
        self.add_widget(self.button)
        self.button.bind(on_press=self.screen_transition_to_First_Page)

    def screen_transition_to_First_Page(self, *args):
        self.manager.current = 'First_Page'


class Object_Detection_Page(Screen):
    def __init__(self, **kwargs):
        super(Object_Detection_Page, self).__init__(**kwargs)

        # Objection Detection Model
        self.button = Button(text="Go Back", size_hint=(.2, .1), pos_hint={"x": 0.0, "y": 0.0})
        self.add_widget(self.button)
        self.button.bind(on_press=self.screen_transition_to_First_Page)

    def screen_transition_to_First_Page(self, *args):
        self.manager.current = 'First_Page'

class LoginWindow(Screen):
    def __init__(self, **kwargs):
        super(LoginWindow, self).__init__(**kwargs)
        self.btn2 = Button(text='Go', size_hint=(.2, .2), pos=(800, 280))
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
