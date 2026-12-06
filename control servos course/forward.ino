
void WalkForwardOnce() {

    // PHASE 1: Prepare right-foot swing
    // Both legs tilt right
    setLegs(
        LEFT_LEG_TILT_RIGHT,
        RIGHT_LEG_TILT_RIGHT
    );

    delay(300);


    // PHASE 2: Move right foot forward
    rightFoot.write(80);

    delay(300);


    // PHASE 3: Reset left foot
    leftFoot.write(100);

    delay(100);


    // PHASE 4: Transfer to opposite leg tilt
    // Both legs tilt left
    setLegs(
        LEFT_LEG_TILT_LEFT,
        RIGHT_LEG_TILT_LEFT
    );

    delay(300);


    // PHASE 5: Move left foot forward
    leftFoot.write(100);

    delay(300);


    // PHASE 6: Reset right foot
    rightFoot.write(90);

    delay(100);
}
