import requests
import vgamepad as vg
import time
import math

PHONE_IP = "YOUR PHONE IP HERE"

gamepad = vg.VX360Gamepad()

MAX_WHEEL_ANGLE = 60
MAX_PEDAL_ANGLE = 60

while True:
    try:
        data = requests.get(
            f"http://{PHONE_IP}:8080/get?graX&graY&graZ",
            timeout=1
        ).json()

        gra_x = data["buffer"]["graX"]["buffer"][0]
        gra_y = data["buffer"]["graY"]["buffer"][0]
        gra_z = data["buffer"]["graZ"]["buffer"][0]

        gravity_angle = math.degrees(
            math.atan2(float(gra_y), float(gra_x))
        )

        z_ratio = float(gra_z) / 9.81

        z_ratio = max(
            -1.0,
            min(1.0, z_ratio)
        )

        Z_angle = math.degrees(
            math.acos(z_ratio)
        )

        # Steering

        wheel_angle = max(
            -MAX_WHEEL_ANGLE,
            min(MAX_WHEEL_ANGLE, gravity_angle)
        )

        # Throttle / Brake
        pedal_angle = 75 - Z_angle

        pedal_angle = max(
            -MAX_PEDAL_ANGLE,
            min(MAX_PEDAL_ANGLE, pedal_angle)
        )

        joystick_x = max(
            -32768,
            min(
                32767,
                int((wheel_angle / MAX_WHEEL_ANGLE) * 32767)
            )
        )

        if pedal_angle > 0:
            throttle = int(
                (pedal_angle / MAX_PEDAL_ANGLE) * 255
            )
            brake = 0

        elif pedal_angle < 0:
            throttle = 0
            brake = int(
                (-pedal_angle / MAX_PEDAL_ANGLE) * 255
            )

        else:
            throttle = 0
            brake = 0

        gamepad.left_joystick(
            x_value=joystick_x,
            y_value=0
        )

        gamepad.right_trigger(value=throttle)
        gamepad.left_trigger(value=brake)

        gamepad.update()

        print(
            f"Steer={wheel_angle:7.2f} | "
            f"Pedal={pedal_angle:7.2f}"
        )

    except Exception as e:
        print(e)