from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
                             QLineEdit, QPushButton, QMessageBox, QSpinBox, 
                             QComboBox, QGroupBox, QGridLayout, QFileDialog,
                             QListWidget, QListWidgetItem, QInputDialog, QDialog,
                             QDialogButtonBox)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QIcon
import sys
import os
import math
import csv
from pathlib import Path
from datetime import datetime

# Add src directory to Python path
src_path = str(Path(__file__).parent.parent)
if src_path not in sys.path:
    sys.path.append(src_path)

from database.database import Database

# Proje kök dizini
PROJECT_ROOT = Path(__file__).parent.parent.parent.parent.parent
OLCUMLER_DIR = PROJECT_ROOT / "olcumler"


class WarehouseDialog(QDialog):
    """Depo bilgilerini almak için dialog"""
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle('Depo Bilgileri')
        self.setModal(True)
        self.setMinimumWidth(350)
        self.setStyleSheet("""
            QDialog {
                background-color: #1a2332;
                color: #e1e8ed;
            }
            QLabel { font-size: 12px; color: #e1e8ed; }
            QLineEdit {
                background-color: #2d3748;
                border: 1px solid #4a5568;
                border-radius: 4px;
                padding: 8px;
                color: #e1e8ed;
            }
            QPushButton {
                background-color: #2563eb;
                color: white;
                border: none;
                border-radius: 4px;
                padding: 8px 16px;
                font-weight: bold;
            }
            QPushButton:hover { background-color: #1d4ed8; }
        """)
        
        layout = QVBoxLayout()
        layout.setSpacing(10)
        
        title = QLabel('Simülasyon için depo boyutlarını girin:')
        title.setStyleSheet('font-weight: bold; font-size: 13px;')
        layout.addWidget(title)
        
        # Depo Adı
        name_layout = QHBoxLayout()
        name_layout.addWidget(QLabel('Depo Adı:'))
        self.name_input = QLineEdit()
        self.name_input.setText('DepoA')
        name_layout.addWidget(self.name_input)
        layout.addLayout(name_layout)
        
        # Genişlik
        width_layout = QHBoxLayout()
        width_layout.addWidget(QLabel('Genişlik (cm):'))
        self.width_input = QLineEdit()
        self.width_input.setText('300')
        self.width_input.setPlaceholderText('X ekseni')
        width_layout.addWidget(self.width_input)
        layout.addLayout(width_layout)
        
        # Yükseklik
        height_layout = QHBoxLayout()
        height_layout.addWidget(QLabel('Yükseklik (cm):'))
        self.height_input = QLineEdit()
        self.height_input.setText('200')
        self.height_input.setPlaceholderText('Z ekseni')
        height_layout.addWidget(self.height_input)
        layout.addLayout(height_layout)
        
        # Uzunluk
        length_layout = QHBoxLayout()
        length_layout.addWidget(QLabel('Uzunluk (cm):'))
        self.length_input = QLineEdit()
        self.length_input.setText('400')
        self.length_input.setPlaceholderText('Y ekseni - derinlik')
        length_layout.addWidget(self.length_input)
        layout.addLayout(length_layout)
        
        # Butonlar
        btn_layout = QHBoxLayout()
        ok_btn = QPushButton('Tamam')
        ok_btn.clicked.connect(self.accept)
        cancel_btn = QPushButton('İptal')
        cancel_btn.setStyleSheet('background-color: #4b5563;')
        cancel_btn.clicked.connect(self.reject)
        btn_layout.addWidget(cancel_btn)
        btn_layout.addWidget(ok_btn)
        layout.addLayout(btn_layout)
        
        self.setLayout(layout)
    
    def get_data(self):
        return {
            'name': self.name_input.text() or 'DepoA',
            'width': self.width_input.text() or '300',
            'height': self.height_input.text() or '200',
            'length': self.length_input.text() or '400'
        }


def hesapla_mckee(uzunluk_cm, genislik_cm, ect=32, kalinlik_mm=4.76, 
                  nem_yuzde=50, sicaklik_c=20, sure_gun=30):
    """McKee Formülü ile Maksimum Üst Ağırlık Hesaplama"""
    h_inch = 2 * (uzunluk_cm + genislik_cm) * 0.393701
    z_inch = kalinlik_mm * 0.0393701
    bct = 5.875 * ect * math.sqrt(h_inch * z_inch)
    
    if nem_yuzde <= 50:
        k1_nem = 1.0
    elif nem_yuzde <= 85:
        k1_nem = 1.3 - (nem_yuzde / 100)
    else:
        k1_nem = 0.45
    
    if 15 <= sicaklik_c <= 25:
        k2_sicaklik = 1.0
    elif sicaklik_c < 10 or sicaklik_c > 35:
        k2_sicaklik = 0.9
    else:
        k2_sicaklik = 1.0
    
    if sure_gun <= 1:
        k3_sure = 1.0
    elif sure_gun <= 7:
        k3_sure = 0.95
    elif sure_gun <= 30:
        k3_sure = 0.85
    elif sure_gun <= 90:
        k3_sure = 0.75
    elif sure_gun <= 180:
        k3_sure = 0.65
    else:
        k3_sure = 0.55
    
    max_ust_lbs = bct * 0.7 * k1_nem * k2_sicaklik * k3_sure
    return round(max_ust_lbs * 0.453592, 1)


class BoxForm(QWidget):
    def __init__(self, measurements=None, image_paths=None):
        super().__init__()
        self.measurements = measurements or {}
        self.image_paths = image_paths or []
        self.db = Database()
        self.selected_folder = None
        self.init_ui()

    def init_ui(self):
        self.setWindowTitle('Kutu Bilgileri - Kayıt')
        self.setGeometry(300, 200, 550, 650)
        self.setStyleSheet("""
            QWidget {
                background-color: #1a2332;
                color: #e1e8ed;
                font-family: 'Segoe UI', Arial, sans-serif;
            }
            QLabel { font-size: 12px; }
            QLineEdit, QSpinBox, QComboBox, QListWidget {
                background-color: #2d3748;
                border: 1px solid #4a5568;
                border-radius: 4px;
                padding: 8px;
                color: #e1e8ed;
                font-size: 12px;
            }
            QLineEdit:focus, QSpinBox:focus, QComboBox:focus {
                border-color: #3b82f6;
            }
            QGroupBox {
                font-weight: bold;
                border: 1px solid #4a5568;
                border-radius: 6px;
                margin-top: 10px;
                padding-top: 10px;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 10px;
                padding: 0 5px;
                color: #10b981;
            }
            QPushButton {
                background-color: #2563eb;
                color: white;
                border: none;
                border-radius: 4px;
                padding: 10px 20px;
                font-size: 12px;
                font-weight: bold;
            }
            QPushButton:hover { background-color: #1d4ed8; }
            QPushButton#btnSecondary {
                background-color: #4b5563;
            }
            QPushButton#btnSecondary:hover { background-color: #374151; }
            QPushButton#btnGreen {
                background-color: #059669;
            }
            QPushButton#btnGreen:hover { background-color: #047857; }
            QPushButton#btnSmall {
                padding: 6px 12px;
                font-size: 11px;
            }
            QListWidget::item {
                padding: 8px;
                border-bottom: 1px solid #3a4a5a;
            }
            QListWidget::item:selected {
                background-color: #2563eb;
            }
        """)

        layout = QVBoxLayout()
        layout.setSpacing(10)
        layout.setContentsMargins(15, 15, 15, 15)

        # Başlık
        title = QLabel('Kutu Ölçüm Sonuçları')
        title.setStyleSheet('font-size: 16px; font-weight: bold; color: #ffffff;')
        layout.addWidget(title)

        # Ölçüm bilgileri
        width = self.measurements.get("width", 0)
        height = self.measurements.get("height", 0)
        depth = self.measurements.get("depth", 0)
        volume = self.measurements.get("volume", 0)
        
        dims_label = QLabel(f'Boyutlar: {width:.1f} x {height:.1f} x {depth:.1f} cm  |  Hacim: {volume:.1f} cm³')
        dims_label.setStyleSheet('color: #10b981; font-size: 13px;')
        layout.addWidget(dims_label)

        # === KAYIT YERİ SEÇİMİ ===
        save_group = QGroupBox("Kayıt Yeri")
        save_layout = QVBoxLayout()
        
        # Mevcut klasörler listesi
        folder_label = QLabel('Mevcut Ölçüm Klasörleri:')
        save_layout.addWidget(folder_label)
        
        self.folder_list = QListWidget()
        self.folder_list.setMaximumHeight(120)
        self.refresh_folder_list()
        save_layout.addWidget(self.folder_list)
        
        # Klasör butonları
        folder_btn_layout = QHBoxLayout()
        
        new_folder_btn = QPushButton('+ Yeni Klasör')
        new_folder_btn.setObjectName('btnGreen')
        new_folder_btn.clicked.connect(self.create_new_folder)
        folder_btn_layout.addWidget(new_folder_btn)
        
        rename_btn = QPushButton('Yeniden Adlandır')
        rename_btn.setObjectName('btnSecondary')
        rename_btn.setObjectName('btnSmall')
        rename_btn.clicked.connect(self.rename_folder)
        folder_btn_layout.addWidget(rename_btn)
        
        refresh_btn = QPushButton('Yenile')
        refresh_btn.setObjectName('btnSecondary')
        refresh_btn.clicked.connect(self.refresh_folder_list)
        folder_btn_layout.addWidget(refresh_btn)
        
        save_layout.addLayout(folder_btn_layout)
        save_group.setLayout(save_layout)
        layout.addWidget(save_group)

        # === MCKEE PARAMETRELERİ ===
        mckee_group = QGroupBox("McKee Hesaplama")
        mckee_layout = QGridLayout()
        mckee_layout.setSpacing(6)

        mckee_layout.addWidget(QLabel('ECT:'), 0, 0)
        self.ect_input = QSpinBox()
        self.ect_input.setRange(23, 71)
        self.ect_input.setValue(32)
        self.ect_input.valueChanged.connect(self.hesapla_max_ust)
        mckee_layout.addWidget(self.ect_input, 0, 1)

        mckee_layout.addWidget(QLabel('Flüt:'), 0, 2)
        self.flut_combo = QComboBox()
        self.flut_combo.addItems(['C (4.76mm)', 'A (4.76mm)', 'B (3.18mm)', 'E (1.59mm)', 'F (0.79mm)'])
        self.flut_combo.currentIndexChanged.connect(self.hesapla_max_ust)
        mckee_layout.addWidget(self.flut_combo, 0, 3)

        mckee_layout.addWidget(QLabel('Nem %:'), 1, 0)
        self.nem_input = QSpinBox()
        self.nem_input.setRange(20, 100)
        self.nem_input.setValue(50)
        self.nem_input.valueChanged.connect(self.hesapla_max_ust)
        mckee_layout.addWidget(self.nem_input, 1, 1)

        mckee_layout.addWidget(QLabel('Sıcaklık °C:'), 1, 2)
        self.sicaklik_input = QSpinBox()
        self.sicaklik_input.setRange(-10, 50)
        self.sicaklik_input.setValue(20)
        self.sicaklik_input.valueChanged.connect(self.hesapla_max_ust)
        mckee_layout.addWidget(self.sicaklik_input, 1, 3)

        mckee_layout.addWidget(QLabel('Süre (gün):'), 2, 0)
        self.sure_input = QSpinBox()
        self.sure_input.setRange(1, 365)
        self.sure_input.setValue(30)
        self.sure_input.valueChanged.connect(self.hesapla_max_ust)
        mckee_layout.addWidget(self.sure_input, 2, 1)

        mckee_layout.addWidget(QLabel('Max Üst:'), 2, 2)
        self.max_ust_label = QLabel('-- kg')
        self.max_ust_label.setStyleSheet('font-weight: bold; color: #f59e0b; font-size: 13px;')
        mckee_layout.addWidget(self.max_ust_label, 2, 3)

        mckee_group.setLayout(mckee_layout)
        layout.addWidget(mckee_group)

        # === KUTU ÖZELLİKLERİ ===
        props_group = QGroupBox("Kutu Özellikleri")
        props_layout = QGridLayout()

        props_layout.addWidget(QLabel('Ağırlık (kg):'), 0, 0)
        self.weight_input = QLineEdit()
        self.weight_input.setPlaceholderText('Örn: 10.5')
        props_layout.addWidget(self.weight_input, 0, 1)

        props_layout.addWidget(QLabel('Öncelik:'), 0, 2)
        self.priority_input = QComboBox()
        self.priority_input.addItems(['1 - Yüksek', '2 - Orta', '3 - Düşük'])
        self.priority_input.setCurrentIndex(1)
        props_layout.addWidget(self.priority_input, 0, 3)

        props_group.setLayout(props_layout)
        layout.addWidget(props_group)

        # Kaydet butonu
        save_button = QPushButton('Kaydet')
        save_button.clicked.connect(self.save_data)
        layout.addWidget(save_button)

        self.setLayout(layout)
        self.hesapla_max_ust()

    def refresh_folder_list(self):
        """Ölçümler klasöründeki alt klasörleri listele"""
        self.folder_list.clear()
        
        if not OLCUMLER_DIR.exists():
            OLCUMLER_DIR.mkdir(parents=True)
        
        folders = sorted([f.name for f in OLCUMLER_DIR.iterdir() if f.is_dir()], reverse=True)
        
        for folder in folders:
            folder_path = OLCUMLER_DIR / folder
            csv_files = list(folder_path.glob("*.csv"))
            img_files = list(folder_path.glob("*.jpg")) + list(folder_path.glob("*.png"))
            
            item_text = f"{folder}  ({len(csv_files)} CSV, {len(img_files)} görsel)"
            item = QListWidgetItem(item_text)
            item.setData(Qt.ItemDataRole.UserRole, folder)
            self.folder_list.addItem(item)
        
        if self.folder_list.count() > 0:
            self.folder_list.setCurrentRow(0)

    def create_new_folder(self):
        """Yeni ölçüm klasörü oluştur - önce depo bilgilerini iste"""
        default_name = datetime.now().strftime("olcum_%Y%m%d_%H%M%S")
        name, ok = QInputDialog.getText(self, 'Yeni Klasör', 
                                         'Klasör adı:', text=default_name)
        if not ok or not name:
            return
            
        new_path = OLCUMLER_DIR / name
        if new_path.exists():
            QMessageBox.warning(self, 'Hata', 'Bu isimde klasör zaten var!')
            return
        
        # Depo bilgilerini iste
        dialog = WarehouseDialog(self)
        if dialog.exec() != 1:
            return
        
        warehouse_data = dialog.get_data()
        
        # Klasörü oluştur
        new_path.mkdir(parents=True)
        
        # Depo CSV dosyasını oluştur
        depo_csv = new_path / "depo.csv"
        with open(depo_csv, 'w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow(['DepoAdi', 'Genislik', 'Yukseklik', 'Uzunluk'])
            writer.writerow([warehouse_data['name'], warehouse_data['width'], 
                           warehouse_data['height'], warehouse_data['length']])
        
        self.refresh_folder_list()
        
        # Yeni oluşturulan klasörü seç
        for i in range(self.folder_list.count()):
            item = self.folder_list.item(i)
            if item.data(Qt.ItemDataRole.UserRole) == name:
                self.folder_list.setCurrentRow(i)
                break
        
        QMessageBox.information(self, 'Başarılı', 
            f'Klasör ve depo bilgisi oluşturuldu!\n\n'
            f'Depo: {warehouse_data["name"]}\n'
            f'Boyutlar: {warehouse_data["width"]}x{warehouse_data["length"]}x{warehouse_data["height"]} cm')

    def rename_folder(self):
        """Seçili klasörü yeniden adlandır"""
        current = self.folder_list.currentItem()
        if not current:
            QMessageBox.warning(self, 'Hata', 'Önce bir klasör seçin!')
            return
        
        old_name = current.data(Qt.ItemDataRole.UserRole)
        new_name, ok = QInputDialog.getText(self, 'Yeniden Adlandır', 
                                             'Yeni ad:', text=old_name)
        if ok and new_name and new_name != old_name:
            old_path = OLCUMLER_DIR / old_name
            new_path = OLCUMLER_DIR / new_name
            
            if new_path.exists():
                QMessageBox.warning(self, 'Hata', 'Bu isimde klasör zaten var!')
                return
            
            old_path.rename(new_path)
            self.refresh_folder_list()

    def get_flut_kalinlik(self):
        flut_map = {0: 4.76, 1: 4.76, 2: 3.18, 3: 1.59, 4: 0.79}
        return flut_map.get(self.flut_combo.currentIndex(), 4.76)

    def hesapla_max_ust(self):
        width = self.measurements.get("width", 30)
        depth = self.measurements.get("depth", 30)
        
        max_ust = hesapla_mckee(
            uzunluk_cm=depth, genislik_cm=width,
            ect=self.ect_input.value(),
            kalinlik_mm=self.get_flut_kalinlik(),
            nem_yuzde=self.nem_input.value(),
            sicaklik_c=self.sicaklik_input.value(),
            sure_gun=self.sure_input.value()
        )
        
        self.max_ust_label.setText(f'{max_ust} kg')
        self.calculated_max_ust = max_ust

    def save_data(self):
        try:
            # Validasyon
            if not self.weight_input.text():
                QMessageBox.warning(self, 'Hata', 'Ağırlık zorunludur!')
                return
            
            current_item = self.folder_list.currentItem()
            if not current_item:
                QMessageBox.warning(self, 'Hata', 'Lütfen bir kayıt klasörü seçin veya yeni oluşturun!')
                return
            
            folder_name = current_item.data(Qt.ItemDataRole.UserRole)
            folder_path = OLCUMLER_DIR / folder_name
            
            weight = float(self.weight_input.text())
            priority = self.priority_input.currentIndex() + 1
            max_weight = self.calculated_max_ust
            
            width = self.measurements.get('width', 0)
            height = self.measurements.get('height', 0)
            depth = self.measurements.get('depth', 0)
            volume = self.measurements.get('volume', 0)

            # Veritabanına kaydet
            self.db.insert_measurement(
                width=width, height=height, depth=depth,
                volume=volume, weight=weight,
                priority=priority, max_weight=max_weight
            )
            
            # CSV dosyasına ekle
            csv_path = folder_path / "kutu_verileri.csv"
            file_exists = csv_path.exists()
            
            with open(csv_path, 'a', newline='', encoding='utf-8') as f:
                writer = csv.writer(f)
                if not file_exists:
                    writer.writerow(['KutuID', 'Genislik', 'Uzunluk', 'Yukseklik', 
                                   'Agirlik', 'Oncelik', 'MaxUst'])
                
                # Kutu ID oluştur
                existing_rows = 0
                if file_exists:
                    with open(csv_path, 'r', encoding='utf-8') as rf:
                        existing_rows = sum(1 for _ in rf) - 1
                
                kutu_id = f"K{existing_rows + 1:03d}"
                writer.writerow([kutu_id, round(width, 1), round(depth, 1), 
                               round(height, 1), round(weight, 1), priority, round(max_weight, 1)])
            
            # Görselleri kopyala
            if self.image_paths:
                import shutil
                for img_path in self.image_paths:
                    if os.path.exists(img_path):
                        img_name = os.path.basename(img_path)
                        dest = folder_path / img_name
                        shutil.copy2(img_path, dest)

            QMessageBox.information(self, 'Başarılı', 
                f'Kutu kaydedildi!\n\n'
                f'Klasör: {folder_name}\n'
                f'Max Üst Yük: {max_weight} kg')
            self.close()

        except ValueError:
            QMessageBox.warning(self, 'Hata', 'Lütfen geçerli bir ağırlık değeri girin!')