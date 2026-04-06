import requests
from bs4 import BeautifulSoup
import spotipy
from spotipy.oauth2 import SpotifyOAuth
import os
import pprint
YOUR_APP_CLIENT_ID = os.environ["SPOTIFY_CLIENT_ID"]
YOUR_APP_CLIENT_SECRET = os.environ["SPOTIFY_CLIENT_SECRET"]

sp = spotipy.Spotify(auth_manager=SpotifyOAuth(client_id=YOUR_APP_CLIENT_ID,
                                               client_secret=YOUR_APP_CLIENT_SECRET,
                                               redirect_uri="https://example.com",
                                               scope="playlist-modify-private",
                                               show_dialog=True,
                                               cache_path="token.txt",
                                               username="Seoin Jeong"))
user_id = sp.current_user()["id"]
date = input("Which year do you want to travel to? Type the date in this format YYYY-MM-DD: ")
header = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/135.0.0.0 Safari/537.36"}
url = f"https://www.billboard.com/charts/hot-100/{date}"
response = requests.get(url=url, headers=header)
response.raise_for_status()
billboard = response.text
soup = BeautifulSoup(billboard, "html.parser")
titles = soup.select("li ul li h3")
song_titles = [title.getText().split() for title in titles]
print(song_titles)
song_url = []
year = date.split("-")[0]
for song in song_titles:
    title = ""
    result = sp.search(q=f"track: {song} year: {year}", type="track", limit=1)
    try:
        song_url.append(result["tracks"]["items"][0]["uri"])
    except IndexError:
        print(f"{song} doesn't exist in Spotify. Skipped.")
print(song_url)
playlist = sp.user_playlist_create(user=user_id, name=f"{date} Billboard 100", public=False)
sp.playlist_add_items(playlist_id=playlist["id"],items=song_url)