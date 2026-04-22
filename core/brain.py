import os
from core.skills import Skills

class Brain:

    def __init__(self):
        self.skills = Skills()

        # 🔐 Allowed actions (strict control)
        self.allowed_actions = [
            "open",
            "search",
            "copy",
            "delete",
            "confirm"
        ]

    # ==============================
    # 🧠 MAIN THINK FUNCTION
    # ==============================
    def process(self, user_input):
        user_input = user_input.lower().strip()

        try:
            action, target, extra = self.parse_command(user_input)

            if action not in self.allowed_actions:
                return "I cannot perform that action"

            return self.execute(action, target, extra)

        except Exception as e:
            return f"Error processing command"

    # ==============================
    # 🧠 SIMPLE COMMAND PARSER
    # ==============================
    def parse_command(self, text):
        text = text.lower()

        # 🔥 DELETE CONFIRMATION
        if text in ["yes", "confirm", "do it"]:
            return "confirm", text, None

        # 🔥 DELETE
        if "delete" in text:
            target = text.replace("delete", "").strip()
            return "delete", target, None

        # 🔥 COPY
        if "copy" in text:
            parts = text.split("to")

            source = parts[0].replace("copy", "").strip()
            destination = parts[1].strip() if len(parts) > 1 else "desktop"

            return "copy", source, destination

        # 🔥 SEARCH
        if "search" in text:
            query = text.replace("search", "").strip()
            return "search", query, None

        # 🔥 OPEN WEBSITE DIRECT
        if ".com" in text or ".in" in text:
            return "open", text, "website"

        # 🔥 OPEN (default)
        if "open" in text:
            target = text.replace("open", "").strip()
            return "open", target, None

        # 🔁 fallback → search
        return "search", text, None

    # ==============================
    # ⚙️ EXECUTION ENGINE
    # ==============================
    def execute(self, action, target, extra):

        # 🔓 OPEN
        if action == "open":
            if extra == "website":
                return self.skills.open_website(target)
            return self.skills.open_file(target)

        # 🌐 SEARCH
        elif action == "search":
            return self.skills.search_web(target)

        # 📋 COPY
        elif action == "copy":
            return self.skills.copy_file(target, extra)

        # ❌ DELETE
        elif action == "delete":
            return self.skills.delete_file(target)

        # ✅ CONFIRM DELETE
        elif action == "confirm":
            return self.skills.confirm_delete(target)

        return "Action not supported"