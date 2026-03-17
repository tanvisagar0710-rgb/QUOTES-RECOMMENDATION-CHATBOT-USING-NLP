import pandas as pd
import random
from rasa_sdk import Action, Tracker
from rasa_sdk.executor import CollectingDispatcher

class ActionGetQuote(Action):

    def name(self):
        return "action_get_quote"

    def run(self, dispatcher, tracker, domain):

        df = pd.read_csv("quotes.csv")

        category = tracker.latest_message['text'].lower()

        filtered = df[df["tags"].str.contains(category, case=False, na=False)]

        if len(filtered) == 0:
            quote = df.sample(1)["quote"].values[0]
        else:
            quote = filtered.sample(1)["quote"].values[0]

        dispatcher.utter_message(text=quote)

        return []