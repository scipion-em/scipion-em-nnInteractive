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

Latest plugin versions
----------------------

If you want to check the latest version and release history go to `CHANGES <https://github.com/scipion-em/scipion-em-nninteractive/blob/master/CHANGES.txt>`_

References
----------

Isensee, F.*, Rokuss, M.*, Krämer, L.*, Dinkelacker, S., Ravindran, A., Stritzke, F., Hamm, B., Wald, T., Langenberg, M., Ulrich, C., Deissler, J., Floca, R., & Maier-Hein, K. (2025). nnInteractive: Redefining 3D Promptable Segmentation. https://arxiv.org/abs/2503.08373
*: equal contribution



