import sqlite3
import csv
import os
from datetime import datetime

class Database:
    def __init__(self, db_name="box_measurements.db"):
        self.db_name = db_name
        self.create_tables()

    def create_tables(self):
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()

        # Kutu olcumleri tablosu - Algo-Demos icin gerekli alanlar
        cursor.execute('''
        CREATE TABLE IF NOT EXISTS box_measurements (
            box_id INTEGER PRIMARY KEY AUTOINCREMENT,
            width REAL NOT NULL,
            height REAL NOT NULL,
            depth REAL NOT NULL,
            volume REAL NOT NULL,
            weight REAL NOT NULL,
            priority INTEGER NOT NULL,
            max_weight REAL NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        ''')

        conn.commit()
        conn.close()

    def insert_measurement(self, width, height, depth, volume, weight, priority, max_weight):
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()

        cursor.execute('''
        INSERT INTO box_measurements (width, height, depth, volume, weight, priority, max_weight)
        VALUES (?, ?, ?, ?, ?, ?, ?)
        ''', (width, height, depth, volume, weight, priority, max_weight))

        conn.commit()
        conn.close()

    def get_all_measurements(self):
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()

        cursor.execute('SELECT * FROM box_measurements ORDER BY created_at DESC')
        measurements = cursor.fetchall()

        conn.close()
        return measurements

    def export_to_csv(self, output_dir="exports"):
        """
        Algo-demos formatinda CSV export
        Format: KutuID,Genislik,Uzunluk,Yukseklik,Agirlik,Oncelik,MaxUst
        """
        if not os.path.exists(output_dir):
            os.makedirs(output_dir)
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = os.path.join(output_dir, f"kutu_verileri_{timestamp}.csv")
        
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        
        cursor.execute('''
        SELECT box_id, width, depth, height, weight, priority, max_weight 
        FROM box_measurements 
        ORDER BY box_id
        ''')
        rows = cursor.fetchall()
        conn.close()
        
        with open(filename, 'w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            # Algo-demos formatinda header
            writer.writerow(['KutuID', 'Genislik', 'Uzunluk', 'Yukseklik', 'Agirlik', 'Oncelik', 'MaxUst'])
            
            for row in rows:
                box_id, width, depth, height, weight, priority, max_weight = row
                # KutuID formatla: K001, K002, ...
                kutu_id = f"K{box_id:03d}"
                writer.writerow([kutu_id, round(width, 1), round(depth, 1), round(height, 1), 
                               round(weight, 1), priority, round(max_weight, 1)])
        
        return filename

    def get_count(self):
        """Toplam kayit sayisi"""
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        cursor.execute('SELECT COUNT(*) FROM box_measurements')
        count = cursor.fetchone()[0]
        conn.close()
        return count