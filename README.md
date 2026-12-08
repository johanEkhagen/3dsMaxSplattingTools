# SplattingTools

3ds Max tools for Gaussian splatting workflows. At present the project has one tool: **Postshot Camera Export**. It writes the animated render camera to a CSV file. Postshot (or other photogrammetry and splatting tools that read this format) can then use the rendered frames with known camera poses.

## Requirements

- 3ds Max with Python (`pymxs`) and **PySide2** (3ds Max 2022–2024).
  3ds Max 2025 and later ship PySide6, so the `from PySide2 import ...` lines must be changed before the tool runs there.

## Installation and launch

1. Copy the `src` folder to a location of your choice, for example `C:\Scripting\SplattingTools\src`.
2. In 3ds Max, run `run.py` (**Scripting → Run Script…**). You can also drag it into a viewport, or add it to a toolbar or menu as a macro.

## Usage

1. Set up the render in **Render Setup**:
   - **View to Render**: the camera you want to export. Lock it to a specific view or use the active view.
   - **Time Output**: Active Time Segment or Range.
   - **Render Output**: the file name, for example `D:\renders\shot.png`. The important is the file name, as the CVS file will contain the output name of each file based on this name.
2. Launch the tool. Click **Update** to see the detected camera, output file name and frame range the tool will use when writing the CSV file.
3. Click **Save CSV**.

## CSV format

```
#name,x,y,alt,heading,pitch,roll,f,px,py,k1,k2,k3,k4,t1,t2
shot.0000.png,120.0000,-340.0000,150.0000,35.00000,80.00000,0.00000,35.00000,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0
```

| Column | Meaning |
|---|---|
| `name` | Image file name per frame: `<stem>.<frame:04d><ext>`, which matches 3ds Max's default sequence naming |
| `x, y, alt` | Camera position in world space, in scene units (no unit conversion) |
| `heading` | Degrees. 0 = looking along +Y, positive values turn toward +X |
| `pitch` | Degrees. 0 = looking straight down, 90 = horizontal, 180 = straight up |
| `roll` | Always `0` (see limitations) |
| `f` | 35 mm-equivalent focal length from the camera's horizontal FOV: `18 / tan(fov/2)` |
| `px, py, k1–k4, t1, t2` | Principal point and lens distortion. Always `0` |

## Limitations

- **Camera roll is not exported.** A camera that rolls (banks) will be wrong in the CSV.
- Lens distortion and principal point offset are always written as zero.
- Exporting **changes the scene state**: it sets the Active Time Segment to the export range and moves the time slider to each frame.
- The `name` column assumes 4-digit frame padding (`shot.0000.png`). If your render output uses other naming, the names will not match the rendered files.
- If the render view index points to a viewport that does not exist in the current layout, the tool switches the viewports to a 4-view layout.

## Files

| File | Purpose |
|---|---|
| [run.py](run.py) | Sets up the import path, reloads the modules and opens the UI |
| [ui.py](ui.py) | The PySide2 dialog (`CSVExportUI`) |
| [ui_tools.py](ui_tools.py) | Reads the render camera, output path and frame range from Render Setup |
| [exportCSV.py](exportCSV.py) | Computes camera poses and writes the CSV |
