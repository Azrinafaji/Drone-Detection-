#include "INDEX.h"  // Make sure this file contains your MAIN_page HTML
#include <WiFi.h>
#include <WiFiUdp.h>
#include <WebServer.h>

#define Buz 14

const char* ssid = "Ball_Detection";     // Hotspot SSID
const char* password = "12345678";           // Hotspot Password

WebServer server(80);
const int udp_port = 4446;

WiFiUDP udp;

int header = 0;
int read_1 = 0, read_2 = 0, read_3 = 0, read_4 = 0;

void handleRoot() {
  server.send(200, "text/html", MAIN_page);
}

void person1() {
  String condition1 = (read_1 == 0) ? "no drone detected" : "Drone Detected";
  server.send(200, "text/html", condition1);
}

// Static IP for the Access Point
IPAddress apIP(192, 168, 5, 1);
IPAddress gateway(192, 168, 5, 1);
IPAddress subnet(255, 255, 255, 0);

void setup() {
  Serial.begin(115200);
  pinMode(Buz, OUTPUT);

  // Set static IP for Access Point
  WiFi.softAPConfig(apIP, gateway, subnet);

  // Start Access Point
  WiFi.softAP(ssid, password);

  delay(100); // Short delay to let AP start
  Serial.println("Access Point started");
  Serial.print("AP IP address: ");
  Serial.println(WiFi.softAPIP());

  // Start UDP listener
  udp.begin(udp_port);

  // Web server routes
  server.on("/", handleRoot);
  server.on("/Person1ADC", person1);
  server.begin();
  Serial.println("HTTP server started");

  digitalWrite(Buz, LOW);
}

void loop() {
  server.handleClient(); // Handle HTTP requests

  int packetSize = udp.parsePacket();
  if (packetSize) {
    uint8_t packetBuffer[packetSize];
    udp.read(packetBuffer, packetSize);

    header = packetBuffer[0];
    read_1 = packetBuffer[3];

    if (read_1 == 1 && header == 1) {
      digitalWrite(Buz, HIGH);
      Serial.println("Ball Detected");
    } else {
      digitalWrite(Buz, LOW);
      Serial.println("NO Ball Detected");
    }
  }
}
