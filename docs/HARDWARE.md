# Hardware Setup Guide

Instructions for setting up ESP32 hardware components.

## Components

- **ESP32-CAM**: Camera module for video streaming
- **ESP32 with Motor Driver**: Vehicle controller
- **Motor Driver Module**: L298N or similar
- **DC Motors**: For vehicle movement (2x)
- **WiFi Router**: For wireless connectivity
- **Micro USB Cables**: For programming and power

## ESP32-CAM Setup

### Hardware Connections

```
ESP32-CAM Pins:
- GND -> GND
- 5V  -> 5V
- U0R -> USB RX (for programming)
- U0T -> USB TX (for programming)
```

### Install Arduino IDE

1. Download from https://www.arduino.cc/en/software
2. Install and open Arduino IDE
3. Add ESP32 board support:
   - File → Preferences
   - Add to "Additional Boards Manager URLs":
     `https://raw.githubusercontent.com/espressif/arduino-esp32/gh-pages/package_esp32_index.json`
   - Tools → Board → Boards Manager
   - Search "ESP32" and install by Espressif Systems

### Upload Camera Firmware

1. Copy `hardware/esp32_camera/Hari_cam.ino` to Arduino IDE
2. Select Board: "ESP32 Wrover Module"
3. Select Port: COM port for ESP32
4. Click Upload
5. Press reset button on ESP32-CAM when upload starts

### Verify Installation

1. Open Serial Monitor (Tools → Serial Monitor)
2. Set baud rate to 115200
3. Restart ESP32
4. Should see WiFi connection message:
   ```
   WiFi connecting...
   Connected! IP address: 192.168.1.100
   ```

### Accessing Video Stream

Open in browser:
```
http://192.168.1.100:81/stream
```

## ESP32 Motor Controller Setup

### Hardware Connections

```
ESP32 -> Motor Driver (L298N)
GPIO 12 -> IN1 (Motor 1 Forward)
GPIO 14 -> IN2 (Motor 1 Backward)
GPIO 27 -> IN3 (Motor 2 Forward)
GPIO 26 -> IN4 (Motor 2 Backward)
GND -> GND

Motor Driver -> Motors
OUT1, OUT2 -> Motor 1
OUT3, OUT4 -> Motor 2
```

### Upload Controller Firmware

1. Copy `hardware/esp32_controller/Hari_client.ino` to Arduino IDE
2. Update WiFi credentials:
   ```cpp
   const char* ssid = "YOUR_SSID";
   const char* password = "YOUR_PASSWORD";
   ```
3. Update IP address if needed:
   ```cpp
   IPAddress ip(192, 168, 1, 101);
   ```
4. Click Upload
5. Verify in Serial Monitor

### Test Commands

```bash
# Forward
curl "http://192.168.1.101/?cmd=F"

# Backward
curl "http://192.168.1.101/?cmd=B"

# Left
curl "http://192.168.1.101/?cmd=L"

# Right
curl "http://192.168.1.101/?cmd=R"

# Stop
curl "http://192.168.1.101/?cmd=S"

# Get GPS (if connected)
curl "http://192.168.1.101/?cmd=GPS"
```

## Network Configuration

### Find ESP32 IP Addresses

1. Open router admin panel (usually 192.168.1.1)
2. Check "Connected Devices" or "DHCP Clients"
3. Find devices named "ESP32" or "esp32-cam"
4. Note their IP addresses

### Setting Static IP (Optional)

In Arduino code:
```cpp
IPAddress ip(192, 168, 1, 100);
IPAddress gateway(192, 168, 1, 1);
IPAddress subnet(255, 255, 255, 0);
WiFi.config(ip, gateway, subnet);
```

## GPS Integration (Optional)

If using GPS module:

1. Connect GPS to ESP32:
   - GPS TX -> ESP32 RX (GPIO 16)
   - GPS RX -> ESP32 TX (GPIO 17)
   - GND -> GND
   - 5V -> 5V

2. Update firmware to parse GPS data
3. Configure in .env:
   ```env
   ESP32_HAS_GPS=true
   ```

## Troubleshooting

### ESP32-CAM Won't Upload

- Hold down Boot button during upload
- Check USB cable is good quality
- Try different USB port
- Install USB drivers

### No WiFi Connection

- Check WiFi credentials in code
- Verify router is on 2.4GHz (not 5GHz)
- Try factory reset of ESP32
- Check router distance

### Camera Stream Not Working

- Verify ESP32-CAM is powered
- Check IP address is correct
- Try accessing IP in browser
- Check firewall isn't blocking port 81

### Motor Commands Not Working

- Verify motor driver connections
- Test motor driver independently
- Check motor power supply
- Use Serial Monitor to debug

### GPS Data Not Showing

- Verify GPS module is connected
- Check GPS module has satellite lock (LED blinks)
- Verify baud rate matches GPS module (usually 9600)
- Test GPS with serial monitor first

## Advanced Configuration

### Adjust Camera Resolution

Edit in Hari_cam.ino:
```cpp
sensor_t * s = esp_camera_sensor_get();
s->set_framesize(s, FRAMESIZE_SVGA);  // Resolution options
s->set_quality(s, 10);                 // Quality (0-63)
```

### Increase Frame Rate

```cpp
s->set_fps(s, 30);  // Frames per second
```

### Motor Speed Control

Use PWM values (0-255):
```cpp
analogWrite(pin, speed);  // Higher = faster
```

## Safety Considerations

- Use voltage regulator for stable power
- Add thermal protection to motors
- Test movement commands manually first
- Keep hands clear during autonomous operation
- Implement emergency stop button

## Performance Tips

1. Position router near testing area
2. Reduce camera resolution for faster processing
3. Use stronger power supply for motors
4. Shield antennas from interference
5. Keep cables short to minimize noise

## References

- [ESP32 Documentation](https://docs.espressif.com/)
- [Arduino ESP32 GitHub](https://github.com/espressif/arduino-esp32)
- [L298N Motor Driver](https://www.electronicwings.com/sensors-modules/l298n-dc-motor-driver)

---

Last Updated: 2024
