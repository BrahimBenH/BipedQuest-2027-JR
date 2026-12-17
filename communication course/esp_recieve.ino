#include <ESP32Servo.h>


void setup() {
 
const int PIN_biped = 2;
    Servo biped ;
 
  biped.attach(PIN_biped);
 


  // put your setup code here, to run once:
    Serial.begin(9600);
}


void loop() {
  // put your main code here, to run repeatedly:


    if (Serial.available()) {
        String data = Serial.readStringUntil('\n');


        int separator = data.indexOf(':');


        if (separator != -1) {
            String command = data.substring(0, separator);
            float value = data.substring(separator + 1).toFloat();


            if (command == "F") {
               biped.write(value)
            }
            else if (command == "R") {
                biped.write(value)
            }
        }
    }


}



