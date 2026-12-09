import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime, date


class CalendarUI:
    def __init__(self, root, db):
        self.root = root
        self.db = db
        self.root.title("Календарь событий")
        self.root.geometry("600x400")
        self.create_main_window()
    
    def create_main_window(self):
        """Создание главного окна приложения"""
        # Очистка окна
        for widget in self.root.winfo_children():
            widget.destroy()
        
        # Заголовок
        title_label = tk.Label(self.root, text="Календарь событий", 
                              font=("Arial", 16, "bold"))
        title_label.pack(pady=20)
        
        # Логотип (создаем простой графический элемент)
        logo_frame = tk.Frame(self.root)
        logo_frame.pack(pady=10)
        
        # Создаем простой логотип в виде текста в рамке
        logo_canvas = tk.Canvas(logo_frame, width=100, height=100, bg="lightblue")
        logo_canvas.pack()
        logo_canvas.create_rectangle(10, 10, 90, 90, fill="white", outline="blue")
        logo_canvas.create_text(50, 50, text="\U0001F4C5", font=("Arial", 30))
        
        # Кнопки
        button_frame = tk.Frame(self.root)
        button_frame.pack(pady=30)
        
        add_button = tk.Button(button_frame, text="Добавить событие", 
                              command=self.open_add_event, 
                              font=("Arial", 12), width=20)
        add_button.pack(pady=10)
        
        view_button = tk.Button(button_frame, text="Просмотр событий", 
                               command=self.open_view_events, 
                               font=("Arial", 12), width=20)
        view_button.pack(pady=10)
    
    def open_add_event(self):
        """Открытие окна добавления события"""
        add_window = tk.Toplevel(self.root)
        add_window.title("Добавить событие")
        add_window.geometry("400x300")
        
        # Заголовок
        title_label = tk.Label(add_window, text="Добавление нового события", 
                              font=("Arial", 14, "bold"))
        title_label.pack(pady=20)
        
        # Форма ввода
        form_frame = tk.Frame(add_window)
        form_frame.pack(pady=20)
        
        # Название события
        tk.Label(form_frame, text="Название события:", font=("Arial", 11)).grid(row=0, column=0, sticky="w", padx=10, pady=5)
        name_entry = tk.Entry(form_frame, width=30, font=("Arial", 11))
        name_entry.grid(row=0, column=1, padx=10, pady=5)
        
        # Дата события
        tk.Label(form_frame, text="Дата события (ГГГГ-ММ-ДД):", font=("Arial", 11)).grid(row=1, column=0, sticky="w", padx=10, pady=5)
        date_entry = tk.Entry(form_frame, width=30, font=("Arial", 11))
        date_entry.grid(row=1, column=1, padx=10, pady=5)
        date_entry.insert(0, datetime.now().strftime("%Y-%m-%d"))
        
        # Кнопки
        button_frame = tk.Frame(add_window)
        button_frame.pack(pady=20)
        
        def save_event():
            name = name_entry.get().strip()
            date_str = date_entry.get().strip()
            
            if not name:
                messagebox.showerror("Ошибка", "Введите название события!")
                return
            
            try:
                event_date = datetime.strptime(date_str, "%Y-%m-%d").date()
            except ValueError:
                messagebox.showerror("Ошибка", "Неверный формат даты! Используйте ГГГГ-ММ-ДД")
                return
            
            # Сохранение в базу данных
            self.db.add_event(name, event_date)
            
            messagebox.showinfo("Успех", "Событие успешно добавлено!")
            add_window.destroy()
        
        save_button = tk.Button(button_frame, text="Сохранить", 
                               command=save_event, font=("Arial", 11), width=15)
        save_button.pack(side="left", padx=10)
        
        cancel_button = tk.Button(button_frame, text="Отмена", 
                                 command=add_window.destroy, font=("Arial", 11), width=15)
        cancel_button.pack(side="left", padx=10)
    
    def open_view_events(self):
        """Открытие окна просмотра событий"""
        view_window = tk.Toplevel(self.root)
        view_window.title("Просмотр событий")
        view_window.geometry("800x600")
        
        # Фрейм а) - текущая дата и день недели (вверху)
        top_frame = tk.Frame(view_window)
        top_frame.pack(fill="x", pady=10)
        
        today = date.today()
        days_ru = ["Понедельник", "Вторник", "Среда", "Четверг", "Пятница", "Суббота", "Воскресенье"]
        current_date_label = tk.Label(top_frame, 
                                     text=f"Сегодня: {today.strftime('%d.%m.%Y')} ({days_ru[today.weekday()]})",
                                     font=("Arial", 12, "bold"))
        current_date_label.pack()
        
        # Основной фрейм для левой и правой части
        main_frame = tk.Frame(view_window)
        main_frame.pack(fill="both", expand=True, padx=10, pady=10)
        
        # Фрейм б) - ввод года и выбор месяца (левая часть)
        left_frame = tk.Frame(main_frame, width=200)
        left_frame.pack(side="left", fill="y", padx=(0, 10))
        left_frame.pack_propagate(False)
        
        tk.Label(left_frame, text="Год:", font=("Arial", 11)).pack(anchor="w", pady=5)
        year_var = tk.StringVar(value=str(today.year))
        year_entry = tk.Entry(left_frame, textvariable=year_var, width=10, font=("Arial", 11))
        year_entry.pack(anchor="w", pady=5)
        
        tk.Label(left_frame, text="Месяц:", font=("Arial", 11)).pack(anchor="w", pady=5)
        months = ["Январь", "Февраль", "Март", "Апрель", "Май", "Июнь",
                 "Июль", "Август", "Сентябрь", "Октябрь", "Ноябрь", "Декабрь"]
        month_var = tk.StringVar(value=months[today.month - 1])
        month_combo = ttk.Combobox(left_frame, textvariable=month_var, values=months, state="readonly", width=15)
        month_combo.pack(anchor="w", pady=5)
        
        # Фрейм в) - вывод информации о событиях (правая часть)
        right_frame = tk.Frame(main_frame)
        right_frame.pack(side="right", fill="both", expand=True)
        
        # Текстовое поле для вывода событий
        events_text = tk.Text(right_frame, wrap="word", font=("Arial", 11), state="disabled")
        events_scroll = tk.Scrollbar(right_frame, command=events_text.yview)
        events_text.configure(yscrollcommand=events_scroll.set)
        
        events_text.pack(side="left", fill="both", expand=True)
        events_scroll.pack(side="right", fill="y")
        
        # Фрейм г) - кнопки (внизу)
        bottom_frame = tk.Frame(view_window)
        bottom_frame.pack(fill="x", pady=10)
        
        def show_events():
            """Отображение событий для выбранного года и месяца"""
            try:
                year = int(year_var.get())
            except ValueError:
                messagebox.showerror("Ошибка", "Введите корректный год!")
                return
            
            month_index = months.index(month_var.get()) + 1
            
            # Получение событий из базы данных
            events = self.db.get_events_by_month(year, month_index)
            
            # Очистка текстового поля
            events_text.config(state="normal")
            events_text.delete("1.0", "end")
            
            if not events:
                events_text.insert("end", "Нет событий для выбранного периода.\n")
            else:
                for event_id, event_date_str, event_name in events:
                    event_date = datetime.strptime(event_date_str, "%Y-%m-%d").date()
                    
                    # День недели
                    day_of_week = days_ru[event_date.weekday()]
                    
                    # Расчет дней до/после события
                    days_diff = (event_date - today).days
                    
                    if days_diff == 0:
                        status = "Сегодня"
                    elif days_diff > 0:
                        status = f"Осталось {days_diff} дн."
                    else:
                        status = f"Прошло {abs(days_diff)} дн."
                    
                    # Форматирование вывода
                    line = f"--- {event_name}\n"
                    line += f"   Дата: {event_date.strftime('%d.%m.%Y')} ({day_of_week})\n"
                    line += f"   Статус: {status}\n"
                    line += "-" * 50 + "\n"
                    
                    events_text.insert("end", line)
            
            events_text.config(state="disabled")
        
        view_button = tk.Button(bottom_frame, text="Просмотр", 
                               command=show_events, font=("Arial", 11), width=15)
        view_button.pack(side="left", padx=10)
        
        back_button = tk.Button(bottom_frame, text="Назад", 
                               command=view_window.destroy, font=("Arial", 11), width=15)
        back_button.pack(side="left", padx=10)