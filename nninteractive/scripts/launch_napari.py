import argparse
import numpy as np
import mrcfile
import napari

# --- Arguments ---------------------------------------------------------
parser = argparse.ArgumentParser()
parser.add_argument("tomo", help="tomogram to segment")
parser.add_argument("output", help="path where the mask will be saved")
parser.add_argument("--input-mask", default=None, help="existing mask to refine")
args = parser.parse_args()

EXISTING = "object 0 - existing mask"

# --- Tomogram ----------------------------------------------------------
with mrcfile.open(args.tomo, permissive=True) as f:
    tomo = f.data.copy()
    voxelSize = f.voxel_size
    origin = f.header.origin

viewer = napari.Viewer()

# Keep a reference to every Labels layer created, BEFORE adding any layer
labelLayers = []
def onInsert(event):
    print("Layer added:", repr(event.value.name), type(event.value).__name__)
    if isinstance(event.value, napari.layers.Labels):
        labelLayers.append(event.value)
viewer.layers.events.inserted.connect(onInsert)

viewer.add_image(tomo, name="tomogram")

# --- Existing mask (optional) ------------------------------------------
if args.input_mask:
    with mrcfile.open(args.input_mask, permissive=True) as f:
        initialMask = f.data.astype(np.int32)
    if initialMask.shape == tomo.shape:
        existingLayer = viewer.add_labels(initialMask, name=EXISTING, opacity=0.5)
        existingLayer.new_colormap()

    else:
        print("Input mask ignored: shape", initialMask.shape,
              "differs from tomogram shape", tomo.shape)

viewer.window.add_plugin_dock_widget("napari-nninteractive")
napari.run()          # blocks here until the user closes napari

# --- Saving ------------------------------------------------------------
objects = [l for l in labelLayers if l.name.startswith("object")]
others = [l for l in labelLayers if not l.name.startswith("object")]

mask = np.zeros(tomo.shape, dtype=np.int16)
label = 0
for layer in objects + others:
    data = np.asarray(layer.data)
    if data.shape != tomo.shape or not data.any():
        continue
    if layer.name == EXISTING:
        # keep the original labels
        mask[data > 0] = data[data > 0]
        label = max(label, int(data.max()))
    else:
        label += 1
        mask[data > 0] = label

if mask.any():
    with mrcfile.new(args.output, overwrite=True) as out:
        out.set_data(mask)
        out.voxel_size = voxelSize
        out.header.origin = origin
    print(f"Mask saved to {args.output}")
else:
    print("No segmentation to save")