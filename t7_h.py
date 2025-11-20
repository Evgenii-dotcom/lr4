import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
import sqlite3

class SQLiteTkinterGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("SQLite GUI - Tkinter")
        self.root.geometry("800x600")
        
        self.db_connection = sqlite3.connect('database.db')
        self.create_widgets()
        self.refresh_tables()
    
    def create_widgets(self):
        notebook = ttk.Notebook(self.root)
        
        tables_frame = ttk.Frame(notebook)
        self.create_tables_tab(tables_frame)
        
        data_frame = ttk.Frame(notebook)
        self.create_data_tab(data_frame)
        
        query_frame = ttk.Frame(notebook)
        self.create_query_tab(query_frame)
        
        notebook.add(tables_frame, text="Управление таблицами")
        notebook.add(data_frame, text="Просмотр данных")
        notebook.add(query_frame, text="SQL Запросы")
        notebook.pack(expand=True, fill='both', padx=10, pady=10)
    
    def create_tables_tab(self, parent):
        ttk.Label(parent, text="Создать таблицу:").pack(anchor='w', pady=(10, 5))
        
        create_frame = ttk.Frame(parent)
        create_frame.pack(fill='x', pady=5)
        
        ttk.Label(create_frame, text="Название:").pack(side='left')
        self.table_name = ttk.Entry(create_frame, width=20)
        self.table_name.pack(side='left', padx=5)
        
        ttk.Label(create_frame, text="Поля:").pack(side='left')
        self.table_fields = ttk.Entry(create_frame, width=40)
        self.table_fields.pack(side='left', padx=5)
        
        ttk.Button(create_frame, text="Создать", 
                  command=self.create_table).pack(side='left', padx=5)
        
        ttk.Label(parent, text="Удалить таблицу:").pack(anchor='w', pady=(20, 5))
        
        delete_frame = ttk.Frame(parent)
        delete_frame.pack(fill='x', pady=5)
        
        ttk.Label(delete_frame, text="Таблица:").pack(side='left')
        self.table_selector = ttk.Combobox(delete_frame, width=20, state='readonly')
        self.table_selector.pack(side='left', padx=5)
        
        ttk.Button(delete_frame, text="Удалить", 
                  command=self.delete_table).pack(side='left', padx=5)
        
        ttk.Label(parent, text="Существующие таблицы:").pack(anchor='w', pady=(20, 5))
        self.tables_list = scrolledtext.ScrolledText(parent, height=8)
        self.tables_list.pack(fill='both', expand=True, pady=5)
        
        ttk.Button(parent, text="Обновить список", 
                  command=self.refresh_tables).pack(pady=5)
    
    def create_data_tab(self, parent):
        select_frame = ttk.Frame(parent)
        select_frame.pack(fill='x', pady=10)
        
        ttk.Label(select_frame, text="Таблица:").pack(side='left')
        self.data_table_selector = ttk.Combobox(select_frame, width=20, state='readonly')
        self.data_table_selector.pack(side='left', padx=5)
        self.data_table_selector.bind('<<ComboboxSelected>>', self.load_table_data)
        
        ttk.Button(select_frame, text="Обновить", 
                  command=self.refresh_data).pack(side='left', padx=5)
        
        tree_frame = ttk.Frame(parent)
        tree_frame.pack(fill='both', expand=True, pady=5)
        
        v_scrollbar = ttk.Scrollbar(tree_frame, orient='vertical')
        h_scrollbar = ttk.Scrollbar(tree_frame, orient='horizontal')
        
        self.data_tree = ttk.Treeview(tree_frame, 
                                     yscrollcommand=v_scrollbar.set,
                                     xscrollcommand=h_scrollbar.set)
        
        v_scrollbar.config(command=self.data_tree.yview)
        h_scrollbar.config(command=self.data_tree.xview)
        
        self.data_tree.pack(side='left', fill='both', expand=True)
        v_scrollbar.pack(side='right', fill='y')
        h_scrollbar.pack(side='bottom', fill='x')
        
        ttk.Label(parent, text="Добавить запись (INSERT запрос):").pack(anchor='w', pady=(10, 5))
        self.insert_query = ttk.Entry(parent, width=80)
        self.insert_query.pack(fill='x', pady=5)
        
        ttk.Button(parent, text="Выполнить INSERT", 
                  command=self.execute_insert).pack(pady=5)
    
    def create_query_tab(self, parent):
        ttk.Label(parent, text="SQL запрос:").pack(anchor='w', pady=(10, 5))
        self.query_text = scrolledtext.ScrolledText(parent, height=6)
        self.query_text.pack(fill='x', pady=5)
        
        btn_frame = ttk.Frame(parent)
        btn_frame.pack(fill='x', pady=5)
        
        ttk.Button(btn_frame, text="Выполнить", 
                  command=self.execute_query).pack(side='left', padx=5)
        ttk.Button(btn_frame, text="Очистить", 
                  command=self.clear_query).pack(side='left', padx=5)
        
        ttk.Label(parent, text="Результаты:").pack(anchor='w', pady=(10, 5))
        
        results_frame = ttk.Frame(parent)
        results_frame.pack(fill='both', expand=True, pady=5)
        
        v_scrollbar = ttk.Scrollbar(results_frame, orient='vertical')
        h_scrollbar = ttk.Scrollbar(results_frame, orient='horizontal')
        
        self.results_tree = ttk.Treeview(results_frame, 
                                        yscrollcommand=v_scrollbar.set,
                                        xscrollcommand=h_scrollbar.set)
        
        v_scrollbar.config(command=self.results_tree.yview)
        h_scrollbar.config(command=self.results_tree.xview)
        
        self.results_tree.pack(side='left', fill='both', expand=True)
        v_scrollbar.pack(side='right', fill='y')
        h_scrollbar.pack(side='bottom', fill='x')
    
    def refresh_tables(self):
        try:
            cursor = self.db_connection.cursor()
            cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
            tables = cursor.fetchall()
            
            table_names = [table[0] for table in tables]
            self.table_selector['values'] = table_names
            self.data_table_selector['values'] = table_names
            
            self.tables_list.delete('1.0', tk.END)
            for table in tables:
                self.tables_list.insert(tk.END, f"• {table[0]}\n")
                
        except sqlite3.Error as e:
            messagebox.showerror("Ошибка", f"Ошибка получения таблиц: {e}")
    
    def create_table(self):
        table_name = self.table_name.get().strip()
        fields = self.table_fields.get().strip()
        
        if not table_name or not fields:
            messagebox.showwarning("Ошибка", "Введите название таблицы и поля!")
            return
        
        try:
            cursor = self.db_connection.cursor()
            query = f"CREATE TABLE IF NOT EXISTS {table_name} ({fields})"
            cursor.execute(query)
            self.db_connection.commit()
            
            messagebox.showinfo("Успех", f"Таблица '{table_name}' создана!")
            self.table_name.delete(0, tk.END)
            self.table_fields.delete(0, tk.END)
            self.refresh_tables()
            
        except sqlite3.Error as e:
            messagebox.showerror("Ошибка", f"Ошибка создания таблицы: {e}")
    
    def delete_table(self):
        table_name = self.table_selector.get()
        
        if not table_name:
            messagebox.showwarning("Ошибка", "Выберите таблицу для удаления!")
            return
        
        result = messagebox.askyesno("Подтверждение", 
                                   f"Вы уверены, что хотите удалить таблицу '{table_name}'?")
        
        if result:
            try:
                cursor = self.db_connection.cursor()
                cursor.execute(f"DROP TABLE {table_name}")
                self.db_connection.commit()
                
                messagebox.showinfo("Успех", f"Таблица '{table_name}' удалена!")
                self.refresh_tables()
                
            except sqlite3.Error as e:
                messagebox.showerror("Ошибка", f"Ошибка удаления таблицы: {e}")
    
    def load_table_data(self, event=None):
        table_name = self.data_table_selector.get()
        
        if not table_name:
            return
        
        try:
            for item in self.data_tree.get_children():
                self.data_tree.delete(item)
            self.data_tree["columns"] = []
            
            cursor = self.db_connection.cursor()
            cursor.execute(f"SELECT * FROM {table_name}")
            data = cursor.fetchall()
            
            cursor.execute(f"PRAGMA table_info({table_name})")
            columns = [column[1] for column in cursor.fetchall()]
            
            self.data_tree["columns"] = columns
            self.data_tree["show"] = "headings"
            
            for col in columns:
                self.data_tree.heading(col, text=col)
                self.data_tree.column(col, width=100)
            
            for row in data:
                self.data_tree.insert("", "end", values=row)
            
        except sqlite3.Error as e:
            messagebox.showerror("Ошибка", f"Ошибка загрузки данных: {e}")
    
    def refresh_data(self):
        current_table = self.data_table_selector.get()
        if current_table:
            self.load_table_data()
    
    def execute_insert(self):
        query = self.insert_query.get().strip()
        
        if not query or not query.upper().startswith('INSERT'):
            messagebox.showwarning("Ошибка", "Введите корректный INSERT запрос!")
            return
        
        try:
            cursor = self.db_connection.cursor()
            cursor.execute(query)
            self.db_connection.commit()
            
            messagebox.showinfo("Успех", "Запись добавлена успешно!")
            self.insert_query.delete(0, tk.END)
            self.refresh_data()
            
        except sqlite3.Error as e:
            messagebox.showerror("Ошибка", f"Ошибка выполнения INSERT: {e}")
    
    def execute_query(self):
        query = self.query_text.get('1.0', tk.END).strip()
        
        if not query:
            messagebox.showwarning("Ошибка", "Введите SQL запрос!")
            return
        
        try:
            for item in self.results_tree.get_children():
                self.results_tree.delete(item)
            self.results_tree["columns"] = []
            
            cursor = self.db_connection.cursor()
            cursor.execute(query)
            
            if query.upper().strip().startswith('SELECT'):
                data = cursor.fetchall()
                
                columns = [description[0] for description in cursor.description]
                
                self.results_tree["columns"] = columns
                self.results_tree["show"] = "headings"
                
                for col in columns:
                    self.results_tree.heading(col, text=col)
                    self.results_tree.column(col, width=100)
                
                for row in data:
                    self.results_tree.insert("", "end", values=row)
                
                messagebox.showinfo("Успех", f"Найдено {len(data)} записей")
            else:
                self.db_connection.commit()
                messagebox.showinfo("Успех", "Запрос выполнен успешно!")
                self.refresh_tables()
                self.refresh_data()
            
        except sqlite3.Error as e:
            messagebox.showerror("Ошибка", f"Ошибка выполнения запроса: {e}")
    
    def clear_query(self):
        self.query_text.delete('1.0', tk.END)
        for item in self.results_tree.get_children():
            self.results_tree.delete(item)
        self.results_tree["columns"] = []
    
    def __del__(self):
        if hasattr(self, 'db_connection') and self.db_connection:
            self.db_connection.close()

if __name__ == "__main__":
    root = tk.Tk()
    app = SQLiteTkinterGUI(root)
    root.mainloop()