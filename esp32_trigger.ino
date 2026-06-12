// ESP32 Code - Upload this via Arduino IDE
// Board: ESP32 Dev Module
// Port: COM12

#define BOOT_BUTTON 0  // GPIO0 is BOOT button

void setup() {
  Serial.begin(115200);
  pinMode(BOOT_BUTTON, INPUT_PULLUP);
  Serial.println("ESP32 Ready - Press BOOT button to trigger automation");
}

void loop() {
  // When BOOT button is pressed (LOW because of pullup)
  if (digitalRead(BOOT_BUTTON) == LOW) {
    Serial.println("TRIGGER");  // Send trigger to Python script
    delay(1000);  // Debounce delay
  }
  delay(50);
}
