import tkinter as tk
from tkinter import ttk, messagebox
import json
from datetime import datetime

DATA_FILE = "data.json"

class TrainingPlannerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Training Planner")
        self.root.geometry("700x500")

        self.create_widgets()
        self.load_data()
        self.update_treeview()

    def create_widgets(self):
        # --- Поля ввода ---
        frame = tk.Frame(self.root)
        frame.pack(pady=10, padx=10, fill='x')

        tk.Label(frame, text="Дата (ГГГГ-ММ-ДД):").grid(row=0, column=0, sticky='e', padx=5)
        self.date_entry = tk.Entry(frame)
        self.date_entry.grid(row=0, column=1, sticky='we', padx=5)

        tk.Label(frame, text="Тип тренировки:").grid(row=1, column=0, sticky='e', padx=5)
        self.type_entry = tk.Entry(frame)
        self.type_entry.grid(row=1, column=1, sticky='we', padx=5)

        tk.Label(frame, text="Длительность (мин):").grid(row=2, column=0, sticky='e', padx=5)
        self.duration_entry = tk.Entry(frame)
        self.duration_entry.grid(row=2, column=1, sticky='we', padx=5)

        # Кнопка добавления
        btn_frame = tk.Frame(frame)
        btn_frame.grid(row=3, column=0, columnspan=2, pady=10)
        self.add_btn = tk.Button(btn_frame, text="Добавить тренировку", command=self.add_training)
        self.add_btn.pack()

        # --- Фильтрация ---
        filter_frame = tk.Frame(self.root)
        filter_frame.pack(pady=5, padx=10, fill='x')

        tk.Label(filter_frame, text="Фильтр по типу:").grid(row=0, column=0, sticky='e', padx=5)
        self.filter_type = tk.Entry(filter_frame)
        self.filter_type.grid(row=0, column=1, sticky='we', padx=5)

        tk.Label(filter_frame, text="Фильтр по дате:").grid(row=1, column=0, sticky='e', padx=5)
        self.filter_date = tk.Entry(filter_frame)
        self.filter_date.grid(row=1, column=1, sticky='we', padx=5)

        filter_btn = tk.Button(filter_frame, text="Применить фильтр", command=self.apply_filter)
        filter_btn.grid(row=2, column=0, columnspan=2, pady=5)

        # --- Таблица ---
        self.tree = ttk.Treeview(self.root, columns=("date", "type", "duration"), show='headings')
        self.tree.heading("date", text="Дата")
        self.tree.heading("type", text="Тип")
        self.tree.heading("duration", text="Длительность (мин)")
        
        self.tree.column("date", width=120)
        self.tree.column("type", width=250)
        self.tree.column("duration", width=120)
        
        self.tree.pack(fill='both', expand=True, padx=10, pady=10)

    def add_training(self):
        date = self.date_entry.get().strip()
        tr_type = self.type_entry.get().strip()
        
        try:
            duration = int(self.duration_entry.get().strip())
            if duration <= 0:
                raise ValueError("Длительность должна быть положительной")
            datetime.strptime(date, "%Y-%m-%d")
            if not tr_type:
                raise ValueError("Тип тренировки не может быть пустым")
                
            self.data.append({"date": date, "type": tr_type, "duration": duration})
            self.save_data()
            self.update_treeview()
            
            # Очистка полей
            self.date_entry.delete(0, 'end')
            self.type_entry.delete(0, 'end')
            self.duration_entry.delete(0, 'end')
            
            messagebox.showinfo("Успех", "Тренировка добавлена!")
            
        except ValueError as e:
            messagebox.showerror("Ошибка валидации", str(e))

    def apply_filter(self):
        filter_type = self.filter_type.get().lower()
        filter_date = self.filter_date.get().strip()
        
        filtered_data = []
        
        for item in self.data:
            match_type = not filter_type or filter_type in item["type"].lower()
            match_date = not filter_date or item["date"] == filter_date
            
            if match_type and match_date:
                filtered_data.append(item)
                
        self.display_data(filtered_data)

    def update_treeview(self):
        for i in self.tree.get_children():
            self.tree.delete(i)
            
        for item in self.data:
            self.tree.insert('', 'end', values=(item["date"], item["type"], item["duration"]))
    
    def display_data(self, data_list):
         for i in self.tree.get_children():
             self.tree.delete(i)
             
         for item in data_list:
             self.tree.insert('', 'end', values=(item["date"], item["type"], item["duration"]))

    def load_data(self):
         try:
             with open(DATA_FILE, 'r') as f:
                 self.data = json.load(f)
         except (FileNotFoundError, json.JSONDecodeError):
             self.data = []

    def save_data(self):
         with open(DATA_FILE, 'w') as f:
             json.dump(self.data, f, indent=4)

if __name__ == "__main__":
    root = tk.Tk()
    app = TrainingPlannerApp(root)
    root.mainloop()