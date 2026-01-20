from flask import Flask, request, jsonify, send_file
from flask_cors import CORS
import subprocess
import sys
import os
import sqlite3
import csv
from datetime import datetime
from io import StringIO

app = Flask(__name__)
CORS(app)

# Paths
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.abspath(os.path.join(BASE_DIR, '..', '..'))
MEASUREMENT_SCRIPT = os.path.join(PROJECT_ROOT, 'volume-measurement', 'Main', 'src', 'core', 'measure_object_size.py')
DATABASE_PATH = os.path.join(PROJECT_ROOT, 'box_measurements.db')
EXPORTS_DIR = os.path.join(PROJECT_ROOT, 'exports')

@app.route('/api/start-measurement', methods=['POST'])
def start_measurement():

    try:
        data = request.get_json() or {}
        camera_url = data.get('camera_url', 'http://192.168.5.61:8080/video')
        
        # Check if script exists
        if not os.path.exists(MEASUREMENT_SCRIPT):
            return jsonify({
                'success': False,
                'error': f'Script not found: {MEASUREMENT_SCRIPT}'
            }), 404
        
        # Run script as non-blocking subprocess (Popen doesn't wait)
        env = os.environ.copy()
        env['CAMERA_URL'] = camera_url
        
        subprocess.Popen(
            [sys.executable, MEASUREMENT_SCRIPT],
            env=env,
            creationflags=subprocess.CREATE_NEW_CONSOLE  # Windows: new console window
        )
        
        return jsonify({
            'success': True,
            'message': 'Measurement started',
            'camera_url': camera_url
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/export-csv', methods=['GET'])
def export_csv():
    """
    Export measurements as CSV in algo-demos format
    Format: KutuID,Genislik,Uzunluk,Yukseklik,Agirlik,Oncelik,MaxUst
    """
    try:
        if not os.path.exists(DATABASE_PATH):
            return jsonify({
                'success': False,
                'error': 'Veritabani bulunamadi. Once olcum yapin.'
            }), 404
        
        conn = sqlite3.connect(DATABASE_PATH)
        cursor = conn.cursor()
        
        # Check if table exists and has data
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='box_measurements'")
        if not cursor.fetchone():
            conn.close()
            return jsonify({
                'success': False,
                'error': 'Tablo bulunamadi. Once olcum yapin.'
            }), 404
        
        cursor.execute('''
        SELECT box_id, width, depth, height, weight, priority, max_weight 
        FROM box_measurements 
        ORDER BY box_id
        ''')
        rows = cursor.fetchall()
        conn.close()
        
        if not rows:
            return jsonify({
                'success': False,
                'error': 'Henuz kayitli olcum yok.'
            }), 404
        
        # Create exports directory
        if not os.path.exists(EXPORTS_DIR):
            os.makedirs(EXPORTS_DIR)
        
        # Generate CSV
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"kutu_verileri_{timestamp}.csv"
        filepath = os.path.join(EXPORTS_DIR, filename)
        
        with open(filepath, 'w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow(['KutuID', 'Genislik', 'Uzunluk', 'Yukseklik', 'Agirlik', 'Oncelik', 'MaxUst'])
            
            for row in rows:
                box_id, width, depth, height, weight, priority, max_weight = row
                kutu_id = f"K{box_id:03d}"
                writer.writerow([kutu_id, round(width, 1), round(depth, 1), round(height, 1), 
                               round(weight, 1), priority, round(max_weight, 1)])
        
        return send_file(filepath, as_attachment=True, download_name=filename)
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/measurements/count', methods=['GET'])
def get_count():
    """Get total measurement count"""
    try:
        if not os.path.exists(DATABASE_PATH):
            return jsonify({'count': 0})
        
        conn = sqlite3.connect(DATABASE_PATH)
        cursor = conn.cursor()
        cursor.execute('SELECT COUNT(*) FROM box_measurements')
        count = cursor.fetchone()[0]
        conn.close()
        
        return jsonify({'count': count})
    except:
        return jsonify({'count': 0})

@app.route('/api/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify({'status': 'ok'})

if __name__ == '__main__':
    print("Starting Flask backend on http://localhost:5000")
    print(f"Measurement script: {MEASUREMENT_SCRIPT}")
    print(f"Database: {DATABASE_PATH}")
    app.run(host='0.0.0.0', port=5000, debug=True)
