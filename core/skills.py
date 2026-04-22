import os
import webbrowser
import subprocess
import shutil

class Skills:

    def __init__(self):

        # 📂 Known folders
        self.folders = {
            "documents": os.path.expanduser("~/Documents"),
            "downloads": os.path.expanduser("~/Downloads"),
            "desktop": os.path.expanduser("~/Desktop")
        }

        # 🔍 Search scope (safe)
        self.search_paths = list(self.folders.values())

        # ⚠️ Delete safety
        self.pending_delete = None

    # ==============================
    # 🧹 TEXT CLEANING
    # ==============================
    def clean_text(self, text):
        return (
            text.lower()
            .replace("open", "")
            .replace("file", "")
            .replace("folder", "")
            .replace("my", "")
            .replace("please", "")
            .strip()
        )

    # ==============================
    # 🔍 FILE SEARCH
    # ==============================
    def find_file(self, name):
        name = name.lower()
        best_match = None

        for base in self.search_paths:
            for root, dirs, files in os.walk(base):
                for f in files:
                    f_lower = f.lower()

                    if name == f_lower:
                        return os.path.join(root, f)

                    if name in f_lower:
                        best_match = os.path.join(root, f)

        return best_match

    # ==============================
    # 🔍 FOLDER SEARCH
    # ==============================
    def find_folder(self, name, base_path=None):
        name = name.lower()
        paths = [base_path] if base_path else self.search_paths

        for base in paths:
            for root, dirs, files in os.walk(base):
                for d in dirs:
                    if name in d.lower():
                        return os.path.join(root, d)

        return None

    # ==============================
    # 📂 OPEN FOLDER (SMART)
    # ==============================
    def open_folder(self, command):
        command = command.lower()

        base_path = None
        if "desktop" in command:
            base_path = self.folders["desktop"]
        elif "documents" in command:
            base_path = self.folders["documents"]
        elif "downloads" in command:
            base_path = self.folders["downloads"]

        folder_name = self.clean_text(command)
        folder_name = (
            folder_name.replace("desktop", "")
            .replace("documents", "")
            .replace("downloads", "")
            .strip()
        )

        if not folder_name:
            return None

        path = self.find_folder(folder_name, base_path)

        if path:
            os.startfile(path)
            return f"Opening folder: {os.path.basename(path)}"

        return None

    # ==============================
    # 📁 OPEN FILE / FOLDER / APP
    # ==============================
    def open_file(self, name):

        # 1️⃣ Try folder
        folder_result = self.open_folder(name)
        if folder_result:
            return folder_result

        clean_name = self.clean_text(name)

        # 2️⃣ Try file
        file_path = self.find_file(clean_name)
        if file_path:
            os.startfile(file_path)
            return f"Opening file: {os.path.basename(file_path)}"

        # 3️⃣ Try app
        return self.open_app(clean_name)

    # ==============================
    # 🖥️ OPEN APPLICATIONS
    # ==============================
    def open_app(self, app_name):
        app_name = app_name.lower()

        # 🔥 App aliases
        app_aliases = {
            "excel": ["excel", "spreadsheet"],
            "word": ["word", "document"],
            "powerpoint": ["powerpoint", "ppt", "presentation"],
            "chrome": ["chrome", "google chrome"],
            "edge": ["edge"],
            "notepad": ["notepad"],
            "vscode": ["vscode", "code"]
        }

        # 🔥 Windows commands
        app_commands = {
            "excel": "start excel",
            "word": "start winword",
            "powerpoint": "start powerpnt",
            "chrome": "start chrome",
            "edge": "start msedge",
            "notepad": "start notepad",
            "vscode": "code"
        }

        for app, keywords in app_aliases.items():
            if any(k in app_name for k in keywords):
                try:
                    subprocess.Popen(app_commands[app], shell=True)
                    return f"Opening {app}"
                except:
                    return f"Failed to open {app}"

        return f"App or file '{app_name}' not found"

    # ==============================
    # 📋 COPY FILE
    # ==============================
    def copy_file(self, source_name, destination="desktop"):
        source = self.find_file(source_name)

        if not source:
            return "File not found"

        dest = self.folders.get(destination, self.folders["desktop"])

        try:
            shutil.copy(source, dest)
            return f"Copied to {destination}"
        except Exception as e:
            return f"Copy failed: {str(e)}"

    # ==============================
    # ❌ DELETE (SAFE)
    # ==============================
    def delete_file(self, name):
        file_path = self.find_file(name)

        if not file_path:
            return "File not found"

        self.pending_delete = file_path
        return f"Are you sure you want to delete '{os.path.basename(file_path)}'? Say YES to confirm."

    def confirm_delete(self, confirmation):
        if confirmation.lower() == "yes" and self.pending_delete:
            try:
                os.remove(self.pending_delete)
                deleted = os.path.basename(self.pending_delete)
                self.pending_delete = None
                return f"Deleted {deleted}"
            except Exception as e:
                return f"Delete failed: {str(e)}"

        self.pending_delete = None
        return "Delete cancelled"

    # ==============================
    # 🌐 SEARCH
    # ==============================
    def search_web(self, query):
        webbrowser.open(f"https://www.google.com/search?q={query}")
        return f"Searching for {query}"

    # ==============================
    # 🌍 OPEN WEBSITE
    # ==============================
    def open_website(self, url):
        if not url.startswith("http"):
            url = "https://" + url

        webbrowser.open(url)
        return f"Opening {url}"