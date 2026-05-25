import tkinter as tk
from tkinter import messagebox
import random
import time

# -------------------------------
# SMART HOME AI PROJECT FOR KIDS
# -------------------------------
# Features:
# 1. Smart Lights
# 2. Smart Fan
# 3. Smart Door Lock
# 4. AI Temperature Sensor
# 5. AI Weather Prediction
# 6. Voice Assistant Simulation
# 7. Security Alarm
# 8. Smart Garden Watering
# 9. Energy Usage Monitor
# 10. Beautiful Smart Home Interface


class SmartHome:
    def __init__(self, root):
        self.root = root
        self.root.title("AI Smart Home for Kids")
        self.root.geometry("1200x750")
        self.root.configure(bg="#dff6ff")

        # Device States
        self.light_on = False
        self.fan_on = False
        self.door_locked = True
        self.alarm_on = False
        self.garden_on = False

        # Variables
        self.temperature = random.randint(20, 35)
        self.energy = 0

        # Title
        title = tk.Label(
            root,
            text="🏠 AI SMART HOME SYSTEM 🏠",
            font=("Arial", 28, "bold"),
            bg="#dff6ff",
            fg="#003049"
        )
        title.pack(pady=10)

        # Main Frame
        self.main_frame = tk.Frame(root, bg="#dff6ff")
        self.main_frame.pack(fill="both", expand=True)

        # LEFT SIDE - HOUSE LAYOUT
        self.house_canvas = tk.Canvas(
            self.main_frame,
            width=700,
            height=600,
            bg="#bde0fe",
            highlightthickness=0
        )
        self.house_canvas.grid(row=0, column=0, padx=20, pady=20)

        # RIGHT SIDE - CONTROL PANEL
        self.control_panel = tk.Frame(
            self.main_frame,
            bg="#90e0ef",
            width=400,
            height=600,
            bd=5,
            relief="ridge"
        )
        self.control_panel.grid(row=0, column=1, padx=10, pady=20, sticky="n")

        self.draw_house()
        self.create_controls()
        self.update_temperature()

    # -----------------------------------
    # DRAW SMART HOME LAYOUT
    # -----------------------------------
    def draw_house(self):
        c = self.house_canvas

        # House Body
        c.create_rectangle(120, 180, 580, 500, fill="#f4a261", width=4)

        # Roof
        c.create_polygon(
            90, 180,
            350, 50,
            610, 180,
            fill="#8d5524",
            outline="black",
            width=3
        )

        # Door
        self.door = c.create_rectangle(
            300, 350, 400, 500,
            fill="brown",
            width=3
        )

        c.create_text(350, 520, text="Smart Door", font=("Arial", 12, "bold"))

        # Windows
        self.window1 = c.create_rectangle(170, 230, 260, 320, fill="yellow")
        self.window2 = c.create_rectangle(440, 230, 530, 320, fill="yellow")

        c.create_text(215, 340, text="Living Room", font=("Arial", 11, "bold"))
        c.create_text(485, 340, text="Bedroom", font=("Arial", 11, "bold"))

        # Garden
        self.garden = c.create_rectangle(50, 520, 650, 590, fill="green")
        c.create_text(350, 605, text="Smart AI Garden", font=("Arial", 12, "bold"))

        # AI Camera
        self.camera = c.create_oval(330, 140, 370, 180, fill="black")
        c.create_text(350, 120, text="AI Security Camera", font=("Arial", 11, "bold"))

        # Temperature Display
        self.temp_text = c.create_text(
            350,
            80,
            text=f"Temperature: {self.temperature}°C",
            font=("Arial", 16, "bold"),
            fill="darkblue"
        )

    # -----------------------------------
    # CONTROL PANEL
    # -----------------------------------
    def create_controls(self):

        heading = tk.Label(
            self.control_panel,
            text="AI DEVICE CONTROLS",
            font=("Arial", 22, "bold"),
            bg="#90e0ef",
            fg="#03045e"
        )
        heading.pack(pady=15)

        # Smart Lights
        self.light_btn = tk.Button(
            self.control_panel,
            text="Turn ON Lights",
            font=("Arial", 14, "bold"),
            bg="#ffd60a",
            width=22,
            command=self.toggle_lights
        )
        self.light_btn.pack(pady=10)

        # Smart Fan
        self.fan_btn = tk.Button(
            self.control_panel,
            text="Turn ON Fan",
            font=("Arial", 14, "bold"),
            bg="#caf0f8",
            width=22,
            command=self.toggle_fan
        )
        self.fan_btn.pack(pady=10)

        # Door Lock
        self.door_btn = tk.Button(
            self.control_panel,
            text="Unlock Door",
            font=("Arial", 14, "bold"),
            bg="#ffb703",
            width=22,
            command=self.toggle_door
        )
        self.door_btn.pack(pady=10)

        # Security Alarm
        self.alarm_btn = tk.Button(
            self.control_panel,
            text="Activate Alarm",
            font=("Arial", 14, "bold"),
            bg="#ef233c",
            fg="white",
            width=22,
            command=self.toggle_alarm
        )
        self.alarm_btn.pack(pady=10)

        # Garden Watering
        self.garden_btn = tk.Button(
            self.control_panel,
            text="Water Garden",
            font=("Arial", 14, "bold"),
            bg="#52b788",
            fg="white",
            width=22,
            command=self.toggle_garden
        )
        self.garden_btn.pack(pady=10)

        # Voice Assistant
        voice_btn = tk.Button(
            self.control_panel,
            text="AI Voice Assistant",
            font=("Arial", 14, "bold"),
            bg="#7209b7",
            fg="white",
            width=22,
            command=self.voice_assistant
        )
        voice_btn.pack(pady=10)

        # Weather Prediction
        weather_btn = tk.Button(
            self.control_panel,
            text="AI Weather Prediction",
            font=("Arial", 14, "bold"),
            bg="#0077b6",
            fg="white",
            width=22,
            command=self.weather_prediction
        )
        weather_btn.pack(pady=10)

        # Energy Usage
        self.energy_label = tk.Label(
            self.control_panel,
            text="Energy Usage: 0 Units",
            font=("Arial", 16, "bold"),
            bg="#90e0ef",
            fg="#023047"
        )
        self.energy_label.pack(pady=20)

        # AI Status
        self.status_label = tk.Label(
            self.control_panel,
            text="AI System Ready ✅",
            font=("Arial", 16, "bold"),
            bg="#90e0ef",
            fg="green"
        )
        self.status_label.pack(pady=10)

    # -----------------------------------
    # SMART LIGHTS
    # -----------------------------------
    def toggle_lights(self):
        if self.light_on:
            self.light_on = False
            self.house_canvas.itemconfig(self.window1, fill="gray")
            self.house_canvas.itemconfig(self.window2, fill="gray")
            self.light_btn.config(text="Turn ON Lights")
            self.status_label.config(text="Lights OFF ❌", fg="red")
            self.energy -= 5
        else:
            self.light_on = True
            self.house_canvas.itemconfig(self.window1, fill="yellow")
            self.house_canvas.itemconfig(self.window2, fill="yellow")
            self.light_btn.config(text="Turn OFF Lights")
            self.status_label.config(text="Lights ON 💡", fg="green")
            self.energy += 5

        self.update_energy()

    # -----------------------------------
    # SMART FAN
    # -----------------------------------
    def toggle_fan(self):
        if self.fan_on:
            self.fan_on = False
            self.fan_btn.config(text="Turn ON Fan")
            self.status_label.config(text="Fan OFF ❌", fg="red")
            self.energy -= 3
        else:
            self.fan_on = True
            self.fan_btn.config(text="Turn OFF Fan")
            self.status_label.config(text="Fan ON 🌪️", fg="blue")
            self.energy += 3

        self.update_energy()

    # -----------------------------------
    # SMART DOOR
    # -----------------------------------
    def toggle_door(self):
        if self.door_locked:
            self.door_locked = False
            self.house_canvas.itemconfig(self.door, fill="lightgreen")
            self.door_btn.config(text="Lock Door")
            self.status_label.config(text="Door Unlocked 🔓", fg="green")
        else:
            self.door_locked = True
            self.house_canvas.itemconfig(self.door, fill="brown")
            self.door_btn.config(text="Unlock Door")
            self.status_label.config(text="Door Locked 🔒", fg="darkblue")

    # -----------------------------------
    # SECURITY ALARM
    # -----------------------------------
    def toggle_alarm(self):
        if self.alarm_on:
            self.alarm_on = False
            self.alarm_btn.config(text="Activate Alarm")
            self.status_label.config(text="Alarm OFF ❌", fg="red")
        else:
            self.alarm_on = True
            self.alarm_btn.config(text="Deactivate Alarm")
            self.status_label.config(text="Security Alarm ACTIVE 🚨", fg="red")
            messagebox.showwarning("Security Alert", "AI Alarm Activated!")

    # -----------------------------------
    # SMART GARDEN
    # -----------------------------------
    def toggle_garden(self):
        if self.garden_on:
            self.garden_on = False
            self.house_canvas.itemconfig(self.garden, fill="green")
            self.garden_btn.config(text="Water Garden")
            self.status_label.config(text="Garden Water OFF 🌱", fg="darkgreen")
        else:
            self.garden_on = True
            self.house_canvas.itemconfig(self.garden, fill="#00b4d8")
            self.garden_btn.config(text="Stop Watering")
            self.status_label.config(text="Garden Watering ON 💧", fg="blue")

    # -----------------------------------
    # AI VOICE ASSISTANT
    # -----------------------------------
    def voice_assistant(self):
        commands = [
            "Turning ON smart lights 💡",
            "Locking smart door 🔒",
            "Checking temperature 🌡️",
            "Activating security system 🚨",
            "Watering the garden 💧",
            "Turning ON smart fan 🌪️"
        ]

        command = random.choice(commands)
        messagebox.showinfo("AI Voice Assistant", command)
        self.status_label.config(text=f"AI Assistant: {command}", fg="purple")

    # -----------------------------------
    # WEATHER PREDICTION
    # -----------------------------------
    def weather_prediction(self):
        weather_list = [
            "Sunny ☀️",
            "Rainy 🌧️",
            "Cloudy ☁️",
            "Stormy ⛈️",
            "Windy 🌪️"
        ]

        weather = random.choice(weather_list)

        messagebox.showinfo(
            "AI Weather Prediction",
            f"Tomorrow's Weather:\n{weather}"
        )

        self.status_label.config(
            text=f"Predicted Weather: {weather}",
            fg="#0077b6"
        )

    # -----------------------------------
    # TEMPERATURE SENSOR
    # -----------------------------------
    def update_temperature(self):
        self.temperature = random.randint(20, 36)

        self.house_canvas.itemconfig(
            self.temp_text,
            text=f"Temperature: {self.temperature}°C"
        )

        # AI Auto Fan Logic
        if self.temperature > 30 and not self.fan_on:
            self.status_label.config(
                text="AI detected high temperature! Turn ON Fan 🌡️",
                fg="orange"
            )

        self.root.after(5000, self.update_temperature)

    # -----------------------------------
    # ENERGY MONITOR
    # -----------------------------------
    def update_energy(self):
        self.energy_label.config(
            text=f"Energy Usage: {self.energy} Units"
        )


# -----------------------------------
# MAIN PROGRAM
# -----------------------------------
root = tk.Tk()
app = SmartHome(root)
root.mainloop()
