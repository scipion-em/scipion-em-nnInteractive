=======================================
Scipion plugin for napari-nnInteractive
=======================================

.. image:: https://img.shields.io/pypi/v/scipion-em-nninteractive.svg
        :target: https://pypi.python.org/pypi/scipion-em-nninteractive
        :alt: PyPI release

.. image:: https://img.shields.io/pypi/l/scipion-em-nninteractive.svg
        :target: https://pypi.python.org/pypi/scipion-em-nninteractive
        :alt: License

.. image:: https://img.shields.io/pypi/pyversions/scipion-em-nninteractive.svg
        :target: https://pypi.python.org/pypi/scipion-em-nninteractive
        :alt: Supported Python versions

.. image:: https://img.shields.io/pypi/dm/scipion-em-nninteractive
        :target: https://pypi.python.org/pypi/scipion-em-nninteractive
        :alt: Downloads

Plugin to use `napari-nnInteractive <https://github.com/MIC-DKFZ/napari-nninteractive/tree/main>`_ within `Scipion <https://scipion-em.github.io/docs/release-3.0.0/index.html>`_ framework. nnInteractive is a method that allows 3D manual segmentation, integrated into Napari image viewer.

Installation
------------

You will need to use `3.0 <https://scipion-em.github.io/docs/release-3.0.0/docs/scipion-modes/how-to-install.html>`_
version of Scipion to run these protocols. To install the plugin, you have two options:


a) Stable version:

.. code-block::

    scipion3 installp -p scipion-em-nninteractive

b) Developer's version

    * download the repository from github:

    .. code-block::

        git clone -b devel https://github.com/scipion-em/scipion-em-nninteractive.git

    * install:

    .. code-block::

        scipion3 installp -p /path/to/scipion-em-nninteractive --devel


How to use
-----------

1. Run the protocol: a window lists the input tomograms with their status (TO DO / DONE).
2. Double-click a tomogram to open it in napari with the nnInteractive panel.
3. Segment one structure, then press **Next object** before starting the next one.
4. Close napari: the segmentation is saved automatically as a mask and the tomogram is marked DONE.
5. Close the tomogram list to generate the output set of masks.

.. image:: https://github.com/MIC-DKFZ/napari-nninteractive/raw/main/imgs/gui_instuctions.png
   :width: 800
   :alt: nnInteractive panel instructions

*Image from the official* `napari-nninteractive <https://github.com/MIC-DKFZ/napari-nninteractive>`_ *repository.*

Refining existing masks
-----------------------

Masks generated previously (for example by an earlier run of this protocol) can be
given as optional input. When the tomogram is opened in napari the existing mask is shown on top of it as a semi-transparent
layer named ``object 0 - existing mask``.

**Editing existing objects (manually)**

1. In the layer list, select ``object 0 - existing mask``.
2. Use the **pick mode** (color picker) and click on the object you want to edit:
   the **label** field is set to that object's value.
3. Edit the object with the napari tools.
4. Repeat steps 2-3 for any other object.

.. image:: nninteractive/existing_mask_doc.png
   :width: 850
   :alt: nnInteractive steps

**Adding new objects**

1. In the nnInteractive panel, initialize the session on the ``tomogram`` layer.
2. Add prompts on the new structure until the segmentation is satisfactory.
3. Press **Next object**.
4. Repeat steps 2-3 for each new object.

**Saving**

When napari is closed, the existing mask (including your manual edits) and all new
objects are saved together in a single mask, each object with its own label.

Tips
-----

- Always press **Next object** before segmenting a different structure: otherwise
  nnInteractive treats all prompts as parts of the same object.
- Make sure the right layer is selected before painting or erasing, so that you do
  not modify another layer by mistake.
- To redo an existing object from scratch with nnInteractive, first delete it from
  ``object 0 - existing mask`` (fill bucket with label ``0``), then segment it as a
  new object.
- Where a new object overlaps an existing one, the new object takes precedence.

Latest plugin versions
----------------------

If you want to check the latest version and release history go to `CHANGES <https://github.com/scipion-em/scipion-em-nninteractive/blob/master/CHANGES.txt>`_

References
----------

Isensee, F.*, Rokuss, M.*, Krämer, L.*, Dinkelacker, S., Ravindran, A., Stritzke, F., Hamm, B., Wald, T., Langenberg, M., Ulrich, C., Deissler, J., Floca, R., & Maier-Hein, K. (2025). nnInteractive: Redefining 3D Promptable Segmentation. https://arxiv.org/abs/2503.08373
*: equal contribution



