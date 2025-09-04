import os
import spotipy
from spotipy.oauth2 import SpotifyClientCredentials
import requests

def get_spotify_client():
    client_id = os.environ.get("SPOTIPY_CLIENT_ID")
    client_secret = os.environ.get("SPOTIPY_CLIENT_SECRET")

    if not client_id or not client_secret:
        raise ValueError("SPOTIPY_CLIENT_ID and SPOTIPY_CLIENT_SECRET environment variables must be set.")

    return spotipy.Spotify(auth_manager=SpotifyClientCredentials(client_id=client_id, client_secret=client_secret))

def get_all_albums(sp, artist_id):
    albums = []
    results = sp.artist_albums(artist_id, album_type='album,single', limit=50)
    albums.extend(results['items'])
    while results['next']:
        results = sp.next(results)
        albums.extend(results['items'])
    return albums

def download_image(url, folder, filename):
    os.makedirs(folder, exist_ok=True)
    filepath = os.path.join(folder, filename)
    try:
        response = requests.get(url, stream=True)
        response.raise_for_status()
        with open(filepath, 'wb') as out_file:
            for chunk in response.iter_content(chunk_size=8192):
                out_file.write(chunk)
        print(f"Downloaded: {filepath}")
        return filepath
    except requests.exceptions.RequestException as e:
        print(f"Error downloading {url}: {e}")
        return None

def get_artist_images(artist_id):
    sp = get_spotify_client()

    # Get artist profile images
    artist_data = sp.artist(artist_id)
    artist_name = artist_data['name'].replace('/', '_') # Sanitize artist name for folder creation
    artist_folder = f"./spotify_images/{artist_name}/artist_profile"
    print(f"Fetching images for artist: {artist_name}")
    artist_image_paths = []
    for i, img in enumerate(artist_data['images']):
        filename = f"artist_profile_{i}_{img['width']}x{img['height']}.jpg"
        downloaded_path = download_image(img['url'], artist_folder, filename)
        if downloaded_path:
            artist_image_paths.append(downloaded_path)

    # Get all album images
    albums = get_all_albums(sp, artist_id)
    album_image_paths = []
    for album in albums:
        album_name = album['name'].replace('/', '_') # Sanitize album name
        album_folder = f"./spotify_images/{artist_name}/albums/{album_name}"
        for i, img in enumerate(album['images']):
            filename = f"album_cover_{i}_{img['width']}x{img['height']}.jpg"
            downloaded_path = download_image(img['url'], album_folder, filename)
            if downloaded_path:
                album_image_paths.append(downloaded_path)
    
    return {"artist_image_paths": artist_image_paths, "album_image_paths": album_image_paths}

if __name__ == "__main__":
    # Example usage: Replace with the actual artist ID
    # You can find artist IDs on Spotify, e.g., from the URL of an artist's page
    # For example, Ed Sheeran's artist ID is '6eUKZXOsPVx2nHjHW9bqj7'
    artist_id = "7LwsFYi5ugJCKFsXmMVyua" # Example artist ID
    
    print(f"Starting image download for artist ID: {artist_id}")
    try:
        result = get_artist_images(artist_id)
        print("\n--- Download Summary ---")
        print(f"Artist profile images downloaded: {len(result['artist_image_paths'])}")
        print(f"Album images downloaded: {len(result['album_image_paths'])}")
        print("All images downloaded to the 'spotify_images' directory.")
    except ValueError as e:
        print(f"Error: {e}")
        print("Please set SPOTIPY_CLIENT_ID and SPOTIPY_CLIENT_SECRET environment variables.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
