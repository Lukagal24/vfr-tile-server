# VFR Tile Server

Flask server that serves VFR chart tiles from MBTiles database.

## Files needed:
- `tile_server.py` - Flask app
- `requirements.txt` - Python dependencies
- `ljla_256.mbtiles` - VFR chart tiles database

## Deployment on Render:

1. Create new Web Service
2. Build Command: `pip install -r requirements.txt`
3. Start Command: `gunicorn tile_server:app`
4. Upload `ljla_256.mbtiles` to the service

## API:

- `GET /` - Status
- `GET /tiles/{z}/{x}/{y}.png` - Get tile

## Usage in Leaflet:

```javascript
var vfrLayer = L.tileLayer('https://your-tile-server.onrender.com/tiles/{z}/{x}/{y}.png', {
    attribution: 'VFR Chart',
    maxZoom: 14
});
```
