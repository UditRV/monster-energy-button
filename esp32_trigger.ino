#include <WiFi.h>
#include <HTTPClient.h>

// Replace these with the exact Wi-Fi name and password used by your laptop.
const char* WIFI_SSID = "YOUR_WIFI_NAME";
const char* WIFI_PASSWORD = "YOUR_WIFI_PASSWORD";

// Laptop IPv4 address and Flask listener endpoint.
const char* TRIGGER_URL = "http://192.168.29.101:5000/trigger";

#define BOOT_BUTTON 0
const unsigned long DEBOUNCE_MS = 250;
const unsigned long WIFI_RETRY_MS = 10000;

bool previousButtonState = HIGH;
unsigned long lastButtonChange = 0;
unsigned long lastWifiAttempt = 0;

void connectWiFi() {
  if (WiFi.status() == WL_CONNECTED) return;

  Serial.print("Connecting to Wi-Fi");
  WiFi.mode(WIFI_STA);
  WiFi.begin(WIFI_SSID, WIFI_PASSWORD);

  unsigned long start = millis();
  while (WiFi.status() != WL_CONNECTED && millis() - start < 20000) {
    delay(500);
    Serial.print(".");
  }

  if (WiFi.status() == WL_CONNECTED) {
    Serial.println("\nWi-Fi connected!");
    Serial.print("ESP32 IP: ");
    Serial.println(WiFi.localIP());
  } else {
    Serial.println("\nWi-Fi connection failed. Will retry.");
  }
}

void sendTrigger() {
  if (WiFi.status() != WL_CONNECTED) {
    Serial.println("No Wi-Fi connection; trigger not sent.");
    return;
  }

  WiFiClient client;
  HTTPClient http;
  http.setConnectTimeout(5000);
  http.setTimeout(5000);

  Serial.println("Sending trigger to laptop...");
  if (http.begin(client, TRIGGER_URL)) {
    int responseCode = http.GET();
    Serial.print("Laptop response: ");
    Serial.println(responseCode);

    if (responseCode > 0) {
      Serial.println(http.getString());
    } else {
      Serial.println("Could not reach laptop listener.");
    }
    http.end();
  } else {
    Serial.println("Could not start HTTP request.");
  }
}

void setup() {
  Serial.begin(115200);
  pinMode(BOOT_BUTTON, INPUT_PULLUP);

  Serial.println("\nMonster Energy Wi-Fi Button");
  connectWiFi();
  previousButtonState = digitalRead(BOOT_BUTTON);
}

void loop() {
  if (WiFi.status() != WL_CONNECTED &&
      millis() - lastWifiAttempt >= WIFI_RETRY_MS) {
    lastWifiAttempt = millis();
    connectWiFi();
  }

  bool buttonState = digitalRead(BOOT_BUTTON);

  if (buttonState != previousButtonState) {
    lastButtonChange = millis();
    previousButtonState = buttonState;
  }

  // Trigger once when the BOOT button is pressed.
  if (buttonState == LOW && millis() - lastButtonChange >= DEBOUNCE_MS) {
    sendTrigger();

    // Wait for release so holding the button cannot send repeated requests.
    while (digitalRead(BOOT_BUTTON) == LOW) {
      delay(20);
    }
    previousButtonState = HIGH;
    lastButtonChange = millis();
  }

  delay(20);
}
