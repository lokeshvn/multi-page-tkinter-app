"""
Multi-page Tkinter app:
- LoginPage
- DashboardPage
- SettingsPage
Uses one Tk root and multiple Frame classes.
"""

import tkinter as tk
from tkinter import ttk


class MultiPageApp(tk.Tk):
    def __init__(self):
        super().__init__()

        self.title("Multi-Page App – Tkinter")
        self.geometry("500x350")
        self.resizable(False, False)

        # shared state (simple example)
        self.current_user = tk.StringVar(value="Guest")

        # container for all pages
        container = ttk.Frame(self)
        container.pack(fill="both", expand=True)

        # dict of page instances
        self.frames = {}

        for PageClass in (LoginPage, DashboardPage, SettingsPage):
            page = PageClass(container, self)
            self.frames[PageClass] = page
            page.grid(row=0, column=0, sticky="nsew")

        self.show_frame(LoginPage)

    def show_frame(self, page_class):
        """Raise the frame to the front."""
        frame = self.frames[page_class]
        frame.tkraise()


class LoginPage(ttk.Frame):
    def __init__(self, parent, controller: MultiPageApp):
        super().__init__(parent)

        self.controller = controller

        title = ttk.Label(self, text="Login", font=("Segoe UI", 18, "bold"))
        title.pack(pady=20)

        form = ttk.Frame(self)
        form.pack(pady=10)

        ttk.Label(form, text="Username:").grid(row=0, column=0, padx=5, pady=5, sticky="e")
        ttk.Label(form, text="Password:").grid(row=1, column=0, padx=5, pady=5, sticky="e")

        self.username_entry = ttk.Entry(form, width=25)
        self.username_entry.grid(row=0, column=1, padx=5, pady=5)

        self.password_entry = ttk.Entry(form, width=25, show="*")
        self.password_entry.grid(row=1, column=1, padx=5, pady=5)

        self.message_label = ttk.Label(self, text="", foreground="red")
        self.message_label.pack(pady=5)

        button_frame = ttk.Frame(self)
        button_frame.pack(pady=10)

        login_btn = ttk.Button(button_frame, text="Login", command=self.handle_login)
        login_btn.grid(row=0, column=0, padx=5)

        quit_btn = ttk.Button(button_frame, text="Quit", command=controller.destroy)
        quit_btn.grid(row=0, column=1, padx=5)

        # Enter key triggers login
        controller.bind("<Return>", lambda event: self.handle_login())

    def handle_login(self):
        username = self.username_entry.get().strip()
        password = self.password_entry.get().strip()

        # dummy credentials; adjust as needed
        if username == "admin" and password == "admin123":
            self.controller.current_user.set(username)
            self.message_label.config(text="")
            self.controller.show_frame(DashboardPage)
        else:
            self.message_label.config(text="Invalid username or password")


class DashboardPage(ttk.Frame):
    def __init__(self, parent, controller: MultiPageApp):
        super().__init__(parent)

        self.controller = controller

        title = ttk.Label(self, text="Dashboard", font=("Segoe UI", 18, "bold"))
        title.pack(pady=20)

        self.welcome_label = ttk.Label(self, text="", font=("Segoe UI", 12))
        self.welcome_label.pack(pady=5)

        buttons = ttk.Frame(self)
        buttons.pack(pady=20)

        settings_btn = ttk.Button(buttons, text="Go to Settings",
                                  command=lambda: controller.show_frame(SettingsPage))
        settings_btn.grid(row=0, column=0, padx=10)

        logout_btn = ttk.Button(buttons, text="Log out",
                                command=lambda: controller.show_frame(LoginPage))
        logout_btn.grid(row=0, column=1, padx=10)

        # update label whenever this page is shown
        self.bind("<<ShowFrame>>", self.on_show)

    def on_show(self, event=None):
        user = self.controller.current_user.get()
        self.welcome_label.config(text=f"Welcome, {user}!")


class SettingsPage(ttk.Frame):
    def __init__(self, parent, controller: MultiPageApp):
        super().__init__(parent)

        self.controller = controller

        title = ttk.Label(self, text="Settings", font=("Segoe UI", 18, "bold"))
        title.pack(pady=20)

        info = ttk.Label(self, text="(Just a dummy settings page for now.)",
                         font=("Segoe UI", 10))
        info.pack(pady=5)

        # example setting: theme name string only
        ttk.Label(self, text="Preferred theme name:").pack(pady=(15, 5))

        self.theme_var = tk.StringVar(value="Default")
        self.theme_entry = ttk.Entry(self, textvariable=self.theme_var, width=25)
        self.theme_entry.pack(pady=5)

        ttk.Button(self, text="Save (mock)", command=self.save_settings).pack(pady=10)

        ttk.Button(self, text="Back to Dashboard",
                   command=lambda: controller.show_frame(DashboardPage)).pack(pady=5)

        self.status_label = ttk.Label(self, text="", foreground="green")
        self.status_label.pack(pady=5)

    def save_settings(self):
        theme = self.theme_var.get().strip()
        if not theme:
            self.status_label.config(text="Theme name cannot be empty", foreground="red")
        else:
            # here you could persist to file later
            self.status_label.config(text=f"Saved theme: {theme}", foreground="green")


if __name__ == "__main__":
    app = MultiPageApp()

    # small trick: fire <<ShowFrame>> when frames are raised
    def _on_frame_configure(event):
        event.widget.event_generate("<<ShowFrame>>")

    for frame in app.frames.values():
        frame.bind("<Visibility>", _on_frame_configure)

    app.mainloop()
