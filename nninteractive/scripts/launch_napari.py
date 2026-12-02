import sys
import numpy as np
import mrcfile
import napari

tomoPath, maskPath = sys.argv[1], sys.argv[2]

# Read the tomogram and its geometry
with mrcfile.open(tomoPath, permissive=True) as f:
    tomo = f.data.copy()
    voxel = f.voxel_size
    origine = f.header.origin

viewer = napari.Viewer()
viewer.add_image(tomo, name="tomogram")

# Reference for every layer created during the session,
# so data are still available even when closing the window
labelLayers = []
def onInsert(event):
    if isinstance(event.value, napari.layers.Labels):
        labelLayers.append(event.value)
viewer.layers.events.inserted.connect(onInsert)

viewer.window.add_plugin_dock_widget("napari-nninteractive")
napari.run()          # stay until the user close napari
# Join all the segmented objects in one mask
mask = np.zeros(tomo.shape, dtype=np.int16)
for i, layer in enumerate(labelLayers, start=1):
    dati = np.asarray(layer.data)
    if dati.shape == tomo.shape and dati.any():
        mask[dati > 0] = i

if mask.any():
    with mrcfile.new(maskPath, overwrite=True) as out:
        out.set_data(mask)
        out.voxel_size = voxel
        out.header.origin = origine
    print(f"Mask saved in {maskPath}")
else:
    print("No segmentation to save")