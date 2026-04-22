import subprocess
import webbrowser
import os

def open_website(url: str):
    """Opens a specific URL in the default web browser."""
    try:
        # Basic security: ensure url starts with http
        if not url.startswith("http"):
            url = "https://" + url
        webbrowser.open(url)
        return f"Successfully opened {url}"
    except Exception as e:
        return f"Failed to open website: {e}"

def open_folder(path: str):
    """Opens a local folder on the PC."""
    try:
        # If the path is just a name like 'Documents', we help find it
        if path.lower() == "documents":
            path = os.path.expanduser("~/Documents")
        
        os.startfile(path)
        return f"Opened folder: {path}"
    except Exception as e:
        return f"Could not open folder. Error: {e}"

# We will export these as a list for Gemini to see
available_tools = {
    "open_website": open_website,
    "open_folder": open_folder
}