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
from kivy.uix.screenmanager import ScreenManager, Screen, FadeTransition, SlideTransition

class Transition_Between_Pages(ScreenManager):
    def __init__(self, **kwargs):
       super(Transition_Between_Pages, self).__init__(**kwargs)


class FirstPage(Screen):
    def __init__(self, **kwargs):
        super(FirstPage, self).__init__(**kwargs)
        self.Button_1 = Button(text="Detection", font_size="20sp", background_color=(1, 1, 1, 1), size=(32, 32), size_hint=(.2, .2), pos_hint = {"x":0.7, "y":0.65})
        self.add_widget(self.Button_1)
        self.Button_1.bind(on_press=self.screen_transition_to_Detection_Page)
        self.Button_2 = Button(text="Graph", font_size="20sp", background_color=(1, 1, 1, 1), color=(1, 1, 1, 1), size=(32, 32), size_hint=(.2, .2), pos_hint = {"x":0.1, "y":0.65})
        self.add_widget(self.Button_2)
        self.Button_2.bind(on_press=self.screen_transition_to_Graph_Page)
        self.Button_3 = Button(text="Reference", font_size="20sp", background_color=(1, 1, 1, 1), color=(1, 1, 1, 1), size=(32, 32), size_hint=(.2, .2), pos_hint = {"x":0.7, "y":0.15})
        self.add_widget(self.Button_3)
        self.Button_3.bind(on_press=self.screen_transition_to_Reference_Page)
        self.Button_4 = Button(text="Exit", font_size="20sp", background_color=(1, 1, 1, 1), color=(1, 1, 1, 1), size=(32, 32), size_hint=(.2, .2), pos_hint = {"x":0.1, "y":0.15})
        self.add_widget(self.Button_4)
        self.Button_4.bind(on_press=self.screen_transition)

    def screen_transition_to_Detection_Page(self, *args):
        self.manager.current = 'Detection_Page'

        # configure spinner object and add to layout
        self.spinnerObject = Spinner(text="Ai detection Type", values=("Python", "Java", "C++", "C", "C#", "PHP"), background_color=(0.784, 0.443, 0.216, 1))

        self.spinnerObject.size_hint = (0.3, 0.2)

        self.spinnerObject.pos_hint = {'x': .0, 'y': .8}

        self.add_widget(self.spinnerObject)

    def screen_transition_to_Graph_Page(self, *args):
        self.manager.current = 'Graph_Page'

    def screen_transition_to_Reference_Page(self, *args):
        self.manager.current = 'Reference Page'
    def screen_transition(self, *args):
        self.manager.current = 'Second Page'

class Detection_Page(Screen):
    def __init__(self, **kwargs):
        super(Detection_Page, self).__init__(**kwargs)

class Graph_Page(Screen):
    def __init__(self, **kwargs):
        super(Graph_Page, self).__init__(**kwargs)

class Reference_Page(Screen):
    def __init__(self, **kwargs):
        super(Reference_Page, self).__init__(**kwargs)


class LoginWindow(Screen):
    def __init__(self, **kwargs):
        super(LoginWindow, self).__init__(**kwargs)
        self.btn2 = Button(text='Go', size_hint=(.2, .2), pos=(800, 280))
        self.add_widget(self.btn2)
        self.btn2.bind(on_press=self.screen_transition)

    def screen_transition(self, *args):
        self.manager.current = 'First_Page'


# Make an App by deriving from the App class
class MainPage(App):

    # define build
    def build(self):
        Transition_Between_Pages = ScreenManager(transition=FadeTransition())
        Transition_Between_Pages.add_widget(LoginWindow(name='Second Page'))
        Transition_Between_Pages.add_widget(FirstPage(name='First_Page'))
        Transition_Between_Pages.add_widget(Detection_Page(name='Detection_Page'))
        Transition_Between_Pages.add_widget(Reference_Page(name='Reference Page'))
        Transition_Between_Pages.add_widget(Graph_Page(name='Graph_Page'))







        # return the layout
        return Transition_Between_Pages
    # Run the app


if __name__ == '__main__':
    MainPage().run()
