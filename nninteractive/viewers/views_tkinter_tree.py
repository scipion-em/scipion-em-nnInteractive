import threading
from os.path import abspath, join, dirname

from pyworkflow.gui.dialog import ToolbarListDialog
from nninteractive import Plugin

class NnInteractiveTomoDialog(ToolbarListDialog):
    """
    This class allows to  call a napari-nnInteractive subprocess for each element of a list of Tomograms.
    """
    def __init__(self, parent, **kwargs):
        self.provider = kwargs.get("provider", None)
        self.prot = kwargs.pop("protocol", None)
        self.masks = kwargs.pop("masks", {})
        ToolbarListDialog.__init__(self, parent,
                                   "Tomogram List",
                                   allowsEmptySelection=False,
                                   itemDoubleClick=self.doubleClickOnTomogram,
                                   allowSelect=False,
                                   cancelButton=True,
                                   lockGui=False,
                                   **kwargs)

    def refresh_gui(self):
        if self.proc.is_alive():
            self.after(1000, self.refresh_gui)
        else:
            self.tree.update()

    def doubleClickOnTomogram(self, e=None):
        self.tomo = e
        self.proc = threading.Thread(target=self.launchNapari_nnInteractiveTomo, args=(self.tomo,))
        self.proc.start()
        self.after(1000, self.refresh_gui)


    # def launchNapari_nnInteractiveTomo(self, tomo):
    #     print("\n==> Running napari-nninteractive Particle Annotator:")
    #     tomoName = abspath(tomo.getFileName())
    #     args = f'"{tomoName}" --plugin napari-mrcfile-reader -w napari-nninteractive'
    #     Plugin.runNnInteractive(self.prot, program='napari',args=args)

    def launchNapari_nnInteractiveTomo(self, tomo):
        print("\n==> Running napari with nnInteractive:")
        script = join(dirname(dirname(__file__)), 'scripts', 'launch_napari.py')
        tomoPath = abspath(tomo.getFileName())
        maskPath = abspath(self.provider.getMaskPath(tomo))
        args = f'"{tomoPath}" "{maskPath}" '

        inputMask = self.masks.get(tomoPath)
        if inputMask:
            args += f' --input-mask {inputMask}'
        Plugin.runNnInteractive(self.prot, program=f'python {script}', args=args, useGpu=False)