print("Loading ui_tools.py")

import os
from pathlib import Path
from pymxs import runtime as rt

def get_render_camera():
    """Return the camera node. If not camera, retrn None"""
    try:
        # If Lock-button is on
        if not rt.rendUseActiveView:
            if rt.rendViewIndex > rt.viewport.numViews:
                # Change to Quad View
                rt.viewport.setLayout(rt.name("layout_4"))

        rt.viewport.activeViewport = rt.rendViewIndex
        
        return rt.viewport.getCamera()
    except Exception:
        return None

def get_render_output_path():
    output_file = rt.rendOutputFilename
    
    if not output_file:
        return None

    path = Path(str(output_file))

    return path.parent

def get_output_filename():
    """Return render output file name, wothout path."""
    try:
        return os.path.basename(rt.rendOutputFilename)
    except Exception:
        return ""


def get_frame_range():
    """Return array of animation frame range, start frame, end frame"""
    try:
        if rt.rendTimeType == 1: #Single frame
            return int(rt.currentTime), int(rt.currentTime)
        elif rt.rendTimeType == 2: #Active time segment
            return int(rt.animationRange.start), int(rt.animationRange.end)
        elif rt.rendTimeType == 3: #User specified Range
            return int(rt.rendStart), int(rt.rendEnd)
        else:
            return None, None
    except Exception:
        return None, None


def commit_render_scene_dialog_if_open():
    """Commit changes in Render Scene Dialog if it is open"""
    try:
        if rt.renderSceneDialog.isOpen() == True:
            rt.renderSceneDialog.commit()
        return True
    except Exception:
        return False