
#include <Servo.h>

// ===============================
// SERVO PINS
// ===============================

const int PIN_LEFT_FOOT  = 13;
const int PIN_LEFT_LEG   = 15;
const int PIN_RIGHT_FOOT = 0;
const int PIN_RIGHT_LEG  = 2;

// ===============================
// SERVO OBJECTS
// ===============================

Servo leftFoot;
Servo rightFoot;
Servo leftLeg;
Servo rightLeg;

// ===============================
// CALIBRATION
// ===============================

// Original Otto Ninja leg calibration
const int LEFT_LEG_HOME  = 60;
const int RIGHT_LEG_HOME = 120;

const int LEFT_LEG_TILT_LEFT  = 100;
const int RIGHT_LEG_TILT_LEFT = 180;

const int LEFT_LEG_TILT_RIGHT  = 0;
const int RIGHT_LEG_TILT_RIGHT = 80;

// TODO: Calibrate these on the actual robot
const int LEFT_FOOT_HOME  = 90;
const int RIGHT_FOOT_HOME = 90;

// Temporary placeholders: determine these experimentally
const int LEFT_FOOT_SWING  = 90;
const int RIGHT_FOOT_SWING = 90;


// ===============================
// HARDWARE ABSTRACTION
// ===============================

void attachServos() {
    leftFoot.attach(PIN_LEFT_FOOT);
    rightFoot.attach(PIN_RIGHT_FOOT);

    leftLeg.attach(PIN_LEFT_LEG);
    rightLeg.attach(PIN_RIGHT_LEG);
}

void setLegs(int leftAngle, int rightAngle) {
    leftLeg.write(leftAngle);
    rightLeg.write(rightAngle);
}

void setFeet(int leftAngle, int rightAngle) {
    leftFoot.write(leftAngle);
    rightFoot.write(rightAngle);
}

void setLegHome() {
    setLegs(LEFT_LEG_HOME, RIGHT_LEG_HOME);
}

void setFootHome() {
    setFeet(LEFT_FOOT_HOME, RIGHT_FOOT_HOME);
}


// ===============================
// INITIALIZATION
// ===============================

void setup() {
    attachServos();

    setFootHome();
    setLegHome();

    delay(1000);
}

void loop() {

}
