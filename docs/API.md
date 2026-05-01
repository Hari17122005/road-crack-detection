# API Reference

Complete REST API documentation for Road Crack Detection System.

## Base URL

```
http://localhost:5000/api
```

## Endpoints

### 1. Health Check

Check if the API is running and healthy.

**Request:**
```
GET /api/health
```

**Response:**
```json
{
  "status": "healthy",
  "service": "Road Crack Detection API"
}
```

**Status Code:** 200

---

### 2. Get Configuration

Retrieve current system configuration.

**Request:**
```
GET /api/config
```

**Response:**
```json
{
  "model": "YOLOv8",
  "confidence_threshold": 0.5,
  "esp32_status": "connected"
}
```

**Status Code:** 200

---

### 3. Detect Cracks in Image

Send an image for crack detection.

**Request:**
```
POST /api/detect/image
Content-Type: multipart/form-data

image: <binary image data>
```

**Parameters:**
- `image` (required): Image file (JPG, PNG, BMP)

**Response:**
```json
{
  "success": true,
  "detections": 3,
  "image_path": "output/api_results/detection_1693478932.jpg"
}
```

**Status Code:** 200 (success) or 400/500 (error)

**Example:**
```bash
curl -X POST -F "image=@road_sample.jpg" \
  http://localhost:5000/api/detect/image
```

---

### 4. Get ESP32 Status

Check ESP32 microcontroller status and GPS coordinates.

**Request:**
```
GET /api/esp32/status
```

**Response:**
```json
{
  "healthy": true,
  "gps": {
    "latitude": 35.6762,
    "longitude": 139.6503
  }
}
```

**Status Code:** 200

---

### 5. Send ESP32 Command

Send movement command to ESP32 controller.

**Request:**
```
POST /api/esp32/command/<cmd>
```

**Parameters:**
- `cmd` (required): Command code
  - `F` - Forward
  - `B` - Backward
  - `L` - Left
  - `R` - Right
  - `S` - Stop
  - `GPS` - Get GPS coordinates

**Response:**
```json
{
  "command": "F",
  "response": "1"
}
```

**Status Code:** 200

**Example:**
```bash
# Move forward
curl -X POST http://localhost:5000/api/esp32/command/F

# Get GPS
curl -X POST http://localhost:5000/api/esp32/command/GPS
```

---

### 6. Send Telegram Alert

Send a Telegram alert message.

**Request:**
```
POST /api/alert/send
Content-Type: application/json

{
  "message": "Road damage detected near downtown"
}
```

**Request Body:**
```json
{
  "message": "Alert message text"
}
```

**Response:**
```json
{
  "success": true,
  "message": "Alert sent"
}
```

**Status Code:** 200

**Example:**
```bash
curl -X POST http://localhost:5000/api/alert/send \
  -H "Content-Type: application/json" \
  -d '{"message": "Critical damage detected"}'
```

---

## Error Responses

### 404 Not Found

```json
{
  "error": "Not found"
}
```

### 400 Bad Request

```json
{
  "error": "No image provided"
}
```

### 500 Internal Server Error

```json
{
  "error": "Internal server error"
}
```

---

## Authentication

Currently, the API has no authentication. For production deployment, implement:
- API Key authentication
- JWT tokens
- OAuth 2.0

---

## Rate Limiting

No rate limiting implemented. For production:
- Implement per-IP rate limits
- Add request queuing
- Monitor API usage

---

## CORS

CORS is enabled for all origins. Restrict in production:

```python
CORS(app, origins=["https://yourdomain.com"])
```

---

## Examples

### Python

```python
import requests
import json

# Health check
response = requests.get('http://localhost:5000/api/health')
print(response.json())

# Detect image
with open('road.jpg', 'rb') as f:
    files = {'image': f}
    response = requests.post('http://localhost:5000/api/detect/image', files=files)
    print(response.json())

# Send alert
data = {'message': 'Test alert'}
response = requests.post('http://localhost:5000/api/alert/send', json=data)
print(response.json())
```

### JavaScript/Node.js

```javascript
// Health check
fetch('http://localhost:5000/api/health')
  .then(r => r.json())
  .then(data => console.log(data));

// Detect image
const formData = new FormData();
formData.append('image', imageFile);
fetch('http://localhost:5000/api/detect/image', {
  method: 'POST',
  body: formData
})
.then(r => r.json())
.then(data => console.log(data));
```

### cURL

```bash
# Health check
curl http://localhost:5000/api/health

# Send command
curl -X POST http://localhost:5000/api/esp32/command/F

# Get status
curl http://localhost:5000/api/esp32/status
```

---

## Deployment

For production deployment:
1. Use a production WSGI server (Gunicorn, uWSGI)
2. Set `DEBUG=False`
3. Implement authentication
4. Enable HTTPS
5. Add request logging
6. Implement rate limiting

```bash
# Production deployment
gunicorn -w 4 -b 0.0.0.0:5000 app.web.app:app
```

---

Last Updated: 2024
