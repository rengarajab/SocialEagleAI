import tkinter as tk
from tkinter import ttk, messagebox
import time
import threading
from datetime import datetime, timedelta

class RaceStopwatch:
    def __init__(self, root):
        self.root = root
        self.root.title("🏃‍♂️ Race Stopwatch Timer 🏃‍♀️")
        self.root.geometry("500x700")
        self.root.configure(bg='#1a1a2e')
        
        # Timer variables
        self.start_time = 0
        self.elapsed_time = 0
        self.is_running = False
        self.laps = []
        self.race_distance = "100m"
        
        # Colors
        self.colors = {
            'bg': '#1a1a2e',
            'card_bg': '#16213e',
            'text': '#ffffff',
            'secondary': '#9ca3af',
            'green': '#10b981',
            'red': '#ef4444',
            'blue': '#3b82f6',
            'yellow': '#f59e0b'
        }
        
        self.setup_ui()
        self.update_timer()
        
    def setup_ui(self):
        # Main container
        main_frame = tk.Frame(self.root, bg=self.colors['bg'])
        main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Header
        header_frame = tk.Frame(main_frame, bg=self.colors['bg'])
        header_frame.pack(fill=tk.X, pady=(0, 20))
        
        title_label = tk.Label(header_frame, 
                              text="🏃‍♂️ RACE TIMER 🏃‍♀️", 
                              font=('Arial', 20, 'bold'),
                              fg=self.colors['text'], 
                              bg=self.colors['bg'])
        title_label.pack()
        
        subtitle_label = tk.Label(header_frame,
                                 text="Precision Stopwatch for Running Races",
                                 font=('Arial', 10),
                                 fg=self.colors['secondary'],
                                 bg=self.colors['bg'])
        subtitle_label.pack()
        
        # Race Distance Selection
        distance_frame = tk.Frame(main_frame, bg=self.colors['card_bg'], relief='raised', bd=2)
        distance_frame.pack(fill=tk.X, pady=(0, 20), padx=10, ipady=10)
        
        tk.Label(distance_frame,
                text="🏆 Race Distance",
                font=('Arial', 12, 'bold'),
                fg=self.colors['text'],
                bg=self.colors['card_bg']).pack(pady=(5, 10))
        
        distance_buttons_frame = tk.Frame(distance_frame, bg=self.colors['card_bg'])
        distance_buttons_frame.pack()
        
        distances = [("100m", "🏃‍♂️💨"), ("500m", "🏃‍♀️🔥"), ("1000m", "🏃‍♂️🏆")]
        
        for i, (dist, emoji) in enumerate(distances):
            btn = tk.Button(distance_buttons_frame,
                           text=f"{dist} {emoji}",
                           font=('Arial', 10, 'bold'),
                           command=lambda d=dist: self.set_distance(d),
                           bg=self.colors['blue'] if dist == self.race_distance else self.colors['card_bg'],
                           fg=self.colors['text'],
                           activebackground=self.colors['blue'],
                           activeforeground=self.colors['text'],
                           relief='raised',
                           bd=2,
                           padx=15,
                           pady=5)
            btn.pack(side=tk.LEFT, padx=5)
            
        # Timer Display
        timer_frame = tk.Frame(main_frame, bg=self.colors['card_bg'], relief='raised', bd=2)
        timer_frame.pack(fill=tk.X, pady=(0, 20), padx=10, ipady=20)
        
        self.time_display = tk.Label(timer_frame,
                                    text="00:00.00",
                                    font=('Arial', 36, 'bold'),
                                    fg=self.colors['green'],
                                    bg=self.colors['card_bg'])
        self.time_display.pack(pady=(10, 5))
        
        tk.Label(timer_frame,
                text="mm:ss.ms precision timing",
                font=('Arial', 8),
                fg=self.colors['secondary'],
                bg=self.colors['card_bg']).pack()
        
        # Status indicator
        self.status_frame = tk.Frame(timer_frame, bg=self.colors['card_bg'])
        self.status_frame.pack(pady=10)
        
        self.status_indicator = tk.Label(self.status_frame,
                                       text="● READY",
                                       font=('Arial', 12, 'bold'),
                                       fg=self.colors['secondary'],
                                       bg=self.colors['card_bg'])
        self.status_indicator.pack()
        
        # Control Buttons
        control_frame = tk.Frame(main_frame, bg=self.colors['bg'])
        control_frame.pack(fill=tk.X, pady=(0, 20))
        
        button_frame = tk.Frame(control_frame, bg=self.colors['bg'])
        button_frame.pack()
        
        self.start_btn = tk.Button(button_frame,
                                  text="▶️\nSTART",
                                  font=('Arial', 12, 'bold'),
                                  command=self.start_timer,
                                  bg=self.colors['green'],
                                  fg=self.colors['text'],
                                  activebackground='#059669',
                                  activeforeground=self.colors['text'],
                                  width=8,
                                  height=3,
                                  relief='raised',
                                  bd=3)
        self.start_btn.pack(side=tk.LEFT, padx=5)
        
        self.stop_btn = tk.Button(button_frame,
                                 text="⏹️\nSTOP",
                                 font=('Arial', 12, 'bold'),
                                 command=self.stop_timer,
                                 bg=self.colors['red'],
                                 fg=self.colors['text'],
                                 activebackground='#dc2626',
                                 activeforeground=self.colors['text'],
                                 width=8,
                                 height=3,
                                 relief='raised',
                                 bd=3,
                                 state=tk.DISABLED)
        self.stop_btn.pack(side=tk.LEFT, padx=5)
        
        self.reset_btn = tk.Button(button_frame,
                                  text="🔄\nRESET",
                                  font=('Arial', 12, 'bold'),
                                  command=self.reset_timer,
                                  bg=self.colors['blue'],
                                  fg=self.colors['text'],
                                  activebackground='#2563eb',
                                  activeforeground=self.colors['text'],
                                  width=8,
                                  height=3,
                                  relief='raised',
                                  bd=3)
        self.reset_btn.pack(side=tk.LEFT, padx=5)
        
        # Lap button (initially hidden)
        self.lap_btn = tk.Button(main_frame,
                                text="🏁 RECORD LAP TIME",
                                font=('Arial', 12, 'bold'),
                                command=self.record_lap,
                                bg=self.colors['yellow'],
                                fg='#000000',
                                activebackground='#d97706',
                                activeforeground='#000000',
                                relief='raised',
                                bd=3,
                                pady=10)
        
        # Lap times display
        self.lap_frame = tk.Frame(main_frame, bg=self.colors['card_bg'], relief='raised', bd=2)
        
        lap_header = tk.Frame(self.lap_frame, bg=self.colors['card_bg'])
        lap_header.pack(fill=tk.X, padx=10, pady=(10, 0))
        
        tk.Label(lap_header,
                text="🏆 Lap Times",
                font=('Arial', 12, 'bold'),
                fg=self.colors['text'],
                bg=self.colors['card_bg']).pack(side=tk.LEFT)
        
        # Scrollable lap list
        lap_container = tk.Frame(self.lap_frame, bg=self.colors['card_bg'])
        lap_container.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Canvas for scrolling
        self.lap_canvas = tk.Canvas(lap_container, bg=self.colors['card_bg'], height=150)
        self.lap_scrollbar = ttk.Scrollbar(lap_container, orient="vertical", command=self.lap_canvas.yview)
        self.lap_scrollable_frame = tk.Frame(self.lap_canvas, bg=self.colors['card_bg'])
        
        self.lap_scrollable_frame.bind(
            "<Configure>",
            lambda e: self.lap_canvas.configure(scrollregion=self.lap_canvas.bbox("all"))
        )
        
        self.lap_canvas.create_window((0, 0), window=self.lap_scrollable_frame, anchor="nw")
        self.lap_canvas.configure(yscrollcommand=self.lap_scrollbar.set)
        
        # Footer
        footer_frame = tk.Frame(main_frame, bg=self.colors['bg'])
        footer_frame.pack(side=tk.BOTTOM, fill=tk.X, pady=(10, 0))
        
        tk.Label(footer_frame,
                text="🏃‍♂️ Professional Race Timing • Millisecond Precision 🏃‍♀️",
                font=('Arial', 8),
                fg=self.colors['secondary'],
                bg=self.colors['bg']).pack()
        
    def set_distance(self, distance):
        """Set the race distance"""
        self.race_distance = distance
        # Update button colors
        for widget in self.root.winfo_children():
            self.update_distance_buttons(widget)
            
    def update_distance_buttons(self, widget):
        """Recursively update distance button colors"""
        for child in widget.winfo_children():
            if isinstance(child, tk.Button) and any(dist in child.cget('text') for dist in ['100m', '500m', '1000m']):
                if self.race_distance in child.cget('text'):
                    child.configure(bg=self.colors['blue'])
                else:
                    child.configure(bg=self.colors['card_bg'])
            elif child.winfo_children():
                self.update_distance_buttons(child)
    
    def format_time(self, elapsed_ms):
        """Format time as MM:SS.MS"""
        total_ms = int(elapsed_ms)
        minutes = total_ms // 60000
        seconds = (total_ms % 60000) // 1000
        milliseconds = (total_ms % 1000) // 10
        
        return f"{minutes:02d}:{seconds:02d}.{milliseconds:02d}"
    
    def get_time_color(self, elapsed_ms):
        """Get color based on time performance"""
        if elapsed_ms < 15000:  # Under 15s - excellent
            return self.colors['green']
        elif elapsed_ms < 30000:  # Under 30s - good
            return self.colors['yellow']
        elif elapsed_ms < 60000:  # Under 1min - average
            return '#ff8c00'  # Orange
        else:  # Over 1min
            return self.colors['red']
    
    def start_timer(self):
        """Start the stopwatch"""
        if not self.is_running:
            self.is_running = True
            self.start_time = time.time() * 1000 - self.elapsed_time
            
            # Update button states
            self.start_btn.configure(state=tk.DISABLED, bg='#6b7280')
            self.stop_btn.configure(state=tk.NORMAL, bg=self.colors['red'])
            
            # Show lap button
            self.lap_btn.pack(fill=tk.X, pady=(0, 20))
            
            # Update status
            self.status_indicator.configure(text="● RUNNING ⚡", fg=self.colors['green'])
    
    def stop_timer(self):
        """Stop the stopwatch"""
        if self.is_running:
            self.is_running = False
            
            # Update button states
            self.start_btn.configure(state=tk.NORMAL, bg=self.colors['green'])
            self.stop_btn.configure(state=tk.DISABLED, bg='#6b7280')
            
            # Hide lap button
            self.lap_btn.pack_forget()
            
            # Update status
            self.status_indicator.configure(text="● STOPPED", fg=self.colors['yellow'])
    
    def reset_timer(self):
        """Reset the stopwatch"""
        self.is_running = False
        self.elapsed_time = 0
        self.start_time = 0
        self.laps.clear()
        
        # Update display
        self.time_display.configure(text="00:00.00", fg=self.colors['green'])
        
        # Update button states
        self.start_btn.configure(state=tk.NORMAL, bg=self.colors['green'])
        self.stop_btn.configure(state=tk.DISABLED, bg='#6b7280')
        
        # Hide lap button and lap frame
        self.lap_btn.pack_forget()
        self.lap_frame.pack_forget()
        
        # Clear lap display
        for widget in self.lap_scrollable_frame.winfo_children():
            widget.destroy()
        
        # Update status
        self.status_indicator.configure(text="● READY", fg=self.colors['secondary'])
    
    def record_lap(self):
        """Record a lap time"""
        if self.is_running:
            lap_time = self.elapsed_time
            lap_number = len(self.laps) + 1
            previous_lap_time = self.laps[-1]['time'] if self.laps else 0
            split_time = lap_time - previous_lap_time
            
            lap_data = {
                'lap': lap_number,
                'time': lap_time,
                'split': split_time,
                'distance': self.race_distance
            }
            
            self.laps.append(lap_data)
            self.update_lap_display()
            
            # Show lap frame if not visible
            if not self.lap_frame.winfo_viewable():
                self.lap_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 20), padx=10)
                self.lap_canvas.pack(side="left", fill="both", expand=True)
                self.lap_scrollbar.pack(side="right", fill="y")
    
    def update_lap_display(self):
        """Update the lap times display"""
        # Clear existing lap widgets
        for widget in self.lap_scrollable_frame.winfo_children():
            widget.destroy()
        
        # Add lap entries
        for i, lap in enumerate(self.laps):
            lap_entry = tk.Frame(self.lap_scrollable_frame, bg='#374151', relief='raised', bd=1)
            lap_entry.pack(fill=tk.X, pady=2, padx=5)
            
            # Lap info
            left_frame = tk.Frame(lap_entry, bg='#374151')
            left_frame.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=10, pady=5)
            
            lap_info = tk.Label(left_frame,
                               text=f"#{lap['lap']} {lap['distance']}",
                               font=('Arial', 10, 'bold'),
                               fg=self.colors['yellow'],
                               bg='#374151')
            lap_info.pack(anchor='w')
            
            # Times
            right_frame = tk.Frame(lap_entry, bg='#374151')
            right_frame.pack(side=tk.RIGHT, padx=10, pady=5)
            
            total_time = tk.Label(right_frame,
                                 text=self.format_time(lap['time']),
                                 font=('Arial', 11, 'bold'),
                                 fg=self.colors['text'],
                                 bg='#374151')
            total_time.pack(anchor='e')
            
            split_time = tk.Label(right_frame,
                                 text=f"Split: {self.format_time(lap['split'])}",
                                 font=('Arial', 8),
                                 fg=self.colors['secondary'],
                                 bg='#374151')
            split_time.pack(anchor='e')
        
        # Update canvas scroll region
        self.lap_canvas.configure(scrollregion=self.lap_canvas.bbox("all"))
    
    def update_timer(self):
        """Update timer display continuously"""
        if self.is_running:
            current_time = time.time() * 1000
            self.elapsed_time = current_time - self.start_time
        
        # Update display
        formatted_time = self.format_time(self.elapsed_time)
        time_color = self.get_time_color(self.elapsed_time)
        
        self.time_display.configure(text=formatted_time, fg=time_color)
        
        # Schedule next update
        self.root.after(10, self.update_timer)  # Update every 10ms

def main():
    """Main function to run the stopwatch app"""
    root = tk.Tk()
    app = RaceStopwatch(root)
    
    # Center window on screen
    root.update_idletasks()
    x = (root.winfo_screenwidth() // 2) - (root.winfo_width() // 2)
    y = (root.winfo_screenheight() // 2) - (root.winfo_height() // 2)
    root.geometry(f"+{x}+{y}")
    
    # Make window non-resizable for better appearance
    root.resizable(False, False)
    
    try:
        root.mainloop()
    except KeyboardInterrupt:
        print("\nStopwatch app closed.")

if __name__ == "__main__":
    main()