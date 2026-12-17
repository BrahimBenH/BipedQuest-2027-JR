#include <Servo.h>
#define antraxe=10
void setup() {
const int PIN_LEFT_FOOT  = 2;
const int PIN_LEFT_LEG   = 3;
const int PIN_RIGHT_FOOT = 4;
const int PIN_RIGHT_LEG  = 5;
const int PIN_CAMERA = 6;
Servo leftFoot;
Servo rightFoot;
Servo leftLeg;
Servo rightLeg;
servo camera;


  attachServos();
  setLegs(90,90);
  setFeet(90,90);
  delay(1500);


 


  // put your setup code here, to run once:
    Serial.begin(9600);
}


void attachServos() {
  camera.attach(PIN_camera);
  leftFoot.attach(PIN_LEFT_FOOT);
  rightFoot.attach(PIN_RIGHT_FOOT);




  leftLeg.attach(PIN_LEFT_LEG);
  rightLeg.attach(PIN_RIGHT_LEG);
}
void camera(angle){
  camera.write(angle);
}


void setLegs(int leftAngle, int rightAngle) {




  leftLeg.write(leftAngle);
  rightLeg.write(rightAngle);
}




void setFeet(int leftAngle, int rightAngle) {




  leftFoot.write(leftAngle);
  rightFoot.write(rightAngle);
}
void move_forward(distance){


int nppc =distance /(antraxe*2) =0;
  setLegs(45,45);
  delay(300);




  for (int i=0;i<nppc ;i++){
  walk(90)
}  




 if distance % (antraxe*2) != 0 {




float alpha=asin((distance%(antraxe *2))/antraxe *2)
      walk(alpha)
}




  setFeet(90,90);
  delay(300);




  setLegs(90,90);
  delay(300);
}




void walk(angle){




  setFeet(90-angle,90+angle);
  delay(300);
 
  setLegs(135,135);
  delay(300);




  setFeet(angle+90,angle+90);
  delay(300);




  setLegs(45,45);
  delay(300);


}
 void turn_right(angle){
  setLegs(135,135);
  delay(300);
  setFeet(90-angle,90);
  delay(300);
  setLegs(90,90);
  delay(300);
 }
 void turn_left(angle){
  setLegs(135,135);
  delay(300);
  setFeet(90-angle,90);
  delay(300);
  setLegs(90,90);
  delay(300);
 }
 void demi_tour(){
  setLegs(45,45);
  delay(300);


  setFeet(90,0);
  delay(300);


  setLegs(135,135);
  delay(300);


  setFeet(0,90);
  delay(300);


  setLegs(90,90);
  delay(300);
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
               move_forward(value);
            }
            else if (command == "R") {
               if (0<value){
                turn_right(value);
               }else
               {
                turn_left(value);


               }
            }
            else if (command=="C"){
              camera(value);
            }
            else if (command=="DT"){
              demi_tour();
            }
        }
    }


}





