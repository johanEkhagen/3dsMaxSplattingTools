print("Loading exportCSV.py")
import math
from pathlib import Path
from pymxs import runtime as rt

def get_frame_no_str(frame_no):
    return f"{int(frame_no):04d}"


def get_render_output_frame_name(frame_no):
    output_file = rt.rendOutputFilename

    if not output_file:
        return None

    path = Path(str(output_file))

    return f"{path.stem}.{get_frame_no_str(frame_no)}{path.suffix}"


def get_safe_norm(v, fallback=None):
    if fallback is None:
        fallback = rt.Point3(0, 1, 0)

    if rt.length(v) < 0.000001:
        return fallback

    return rt.normalize(v)


def get_heading_pitch_roll_from_tm(
    tm,
    top_heading_offset=0.0,
    down_heading=0.0
):
    forward = get_safe_norm(-tm.row3, rt.Point3(0, 1, 0))

    heading = math.degrees(math.atan2(forward.x, forward.y))

    horiz = math.sqrt(
        forward.x * forward.x +
        forward.y * forward.y
    )

    pitch = math.degrees(
        math.atan2(horiz, -forward.z)
    )

    if horiz < 0.0005 and forward.z > 0:
        heading = top_heading_offset

        while heading > 180.0:
            heading -= 360.0

        while heading < -180.0:
            heading += 360.0

    if horiz < 0.0005 and forward.z < 0:
        heading = down_heading

    return heading, pitch, 0.0


def get_cam_35mm_focal(cam):
    return 18.0 / math.tan(math.radians(cam.fov) / 2.0)


def export_csv(cam, csv_path, start_frame, end_frame):
    """Export CSV file from Camera, CSV path, start frame and end frame"""
    if cam is None:
        print("No Camera is specified.")
        return False

    if start_frame > end_frame:
        print("No animation range is specified.")
        return False

    try:
        rt.animationRange = rt.Interval(start_frame,end_frame) # Set start and end frame of Time Segement.

        csv_path = Path(csv_path)
        
        csv_path.parent.mkdir(parents=True, exist_ok=True)
        
        f = open(csv_path, "w", newline="", encoding="utf-8")
        
        f.write(
            "#name,x,y,alt,heading,pitch,roll,f,px,py,k1,k2,k3,k4,t1,t2\n"
        )
        
        for frame_no in range(int(start_frame),int(end_frame) + 1):
            # with rt.atTime(frame_no):
            rt.sliderTime = frame_no

            tm = cam.transform

            pos = tm.translation

            heading, pitch, roll = (
                get_heading_pitch_roll_from_tm(
                    tm,
                    0.0,
                    0.0,
                )
            )

            focal = get_cam_35mm_focal(cam)

            image_name = ( get_render_output_frame_name(frame_no) )
            if image_name is None:
                print(f"Error: Could not find Frame name for {frame_no}")
            else:
                f.write(
                    f"{image_name},"
                    f"{pos.x:.4f},{pos.y:.4f},{pos.z:.4f},"
                    f"{heading:.5f},{pitch:.5f},{roll:.5f},"
                    f"{focal:.5f},"
                    "0.0,0.0,"
                    "0.0,0.0,0.0,0.0,"
                    "0.0,0.0\n"
                )

        f.close()

        return True

    except Exception as ex:
        print(f"CSV export failed: {ex}")
        return False

