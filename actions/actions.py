# This files contains your custom actions which can be used to run
# custom Python code.
#
# See this guide on how to implement these action:
# https://rasa.com/docs/rasa/custom-actions


# This is a simple example for a custom action which utters "Hello World!"
import requests

from typing import Any, Text, Dict, List

from rasa_sdk import Action, Tracker
from rasa_sdk.executor import CollectingDispatcher
from rasa_sdk.events import SlotSet

class ActionFunnyDummyJokes(Action):

    def name(self) -> Text:
        return "action_funny_dummy_jokes"

    def run(
            self, 
            dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:

        try: 
            response = requests.get(
                "https://official-joke-api.appspot.com/random_joke",
                timeout=5
            )
        
            joke = response.json()
            text = f"{joke['setup']}... Punchline {joke['punchline']}"
            
            dispatcher.utter_message(text=text)
            return [SlotSet("last_joke_setup", joke["setup"])]
        
        except requests.exceptions.RequestException as e:
            print(f"Joke API failed: {e}")
            text = "I couldn't fetch a joke right now, but here's a virtual high five instead! 🖐️... for you, insignifican being."
            dispatcher.utter_message(text=text)
            return []

        