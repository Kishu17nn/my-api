from fastapi import FastAPI

app = FastAPI()

profile = {
    "name": "Alekh",
    "nickname": "Kishu",
    "bio": "Musician and BBA student in Delhi, sharing original music and building things.",
    "music": {
        "youtube": "https://www.youtube.com/@kishu17n",
        "other": "PUT ANOTHER MUSIC LINK HERE"
    },
    "instagram": "https://www.instagram.com/kishu17n/",
    "moctale_profile": "https://www.moctale.in/u/Kishu17n"
}

@app.get("/")
def home():
    return profile
