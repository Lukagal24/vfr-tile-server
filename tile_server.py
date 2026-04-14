from flask import Flask, send_file, jsonify
from flask_cors import CORS
import sqlite3
import io

app = Flask(__name__)
CORS(app)  # Allow all origins

MBTILES_FILE = 'ljla_256.mbtiles'

@app.route('/')
def home():
    return jsonify({
        'status': 'VFR Tile Server Running',
        'endpoint': '/tiles/{z}/{x}/{y}.png',
        'source': 'Ljubljana VFR Chart'
    })

@app.route('/tiles/<int:z>/<int:x>/<int:y>.png')
def get_tile(z, x, y):
    try:
        # MBTiles uses TMS scheme, Leaflet uses XYZ
        # Convert Y coordinate: tms_y = (2^z - 1) - xyz_y
        tms_y = (2 ** z - 1) - y
        
        conn = sqlite3.connect(MBTILES_FILE)
        cursor = conn.cursor()
        
        # Query tile from database
        cursor.execute(
            "SELECT tile_data FROM tiles WHERE zoom_level=? AND tile_column=? AND tile_row=?",
            (z, x, tms_y)
        )
        
        result = cursor.fetchone()
        conn.close()
        
        if result:
            tile_data = result[0]
            return send_file(
                io.BytesIO(tile_data),
                mimetype='image/png'
            )
        else:
            # Return transparent tile if not found
            return '', 404
            
    except Exception as e:
        print(f"Error: {e}")
        return '', 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
