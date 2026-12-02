# -*- coding: utf-8 -*-
# **************************************************************************
# *
# * Authors:     Scipion Team
# *
# * National Center of Biotechnology, CSIC, Spain
# *
# * This program is free software; you can redistribute it and/or modify
# * it under the terms of the GNU General Public License as published by
# * the Free Software Foundation; either version 2 of the License, or
# * (at your option) any later version.
# *
# * This program is distributed in the hope that it will be useful,
# * but WITHOUT ANY WARRANTY; without even the implied warranty of
# * MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# * GNU General Public License for more details.
# *
# * You should have received a copy of the GNU General Public License
# * along with this program; if not, write to the Free Software
# * Foundation, Inc., 59 Temple Place, Suite 330, Boston, MA
# * 02111-1307  USA
# *
# *  All comments concerning this program package may be sent to the
# *  e-mail address 'scipion@cnb.csic.es'
# *
# **************************************************************************
import datetime
from enum import Enum

from nninteractive.viewers.NnInteractiveTomogramProvider import NnInteractiveTomogramProvider
from pyworkflow.constants import BETA
import pyworkflow.protocol.params as params
from pyworkflow.utils import Message
from pyworkflow.object import Integer
from pwem.protocols import EMProtocol
from tomo.objects import SetOfTomoMasks
from nninteractive.viewers.views_tkinter_tree import NnInteractiveTomoDialog
from pyworkflow.protocol import GPU_LIST


class Napari_nnInteractive_output:
    masks = SetOfTomoMasks


class ProtNapari_nnInteractive(EMProtocol):
    """
    Napari plugin for nnInteractive for manual 3D segmentation
    """
    _label = 'Manual 3D segmentation'
    _possibleOutputs = Napari_nnInteractive_output
    _devStatus = BETA
    _program = 'napari-nninteractive'
    _plugin = 'napari-mrc-filereader'

    # -------------------------- DEFINE param functions ----------------------
    def _defineParams(self, form):
        form.addSection(label=Message.LABEL_INPUT)
        form.addParam('inputTomograms', params.PointerParam, label="Input Tomograms", important=True,
                      pointerClass='SetOfTomograms',
                      help='Select the Tomogram to be used during segmentation.')

        form.addHidden(GPU_LIST, params.StringParam,
                       default='0',
                       label="Choose GPU IDs",
                       help=""
                       )

    # --------------------------- INSERT step functions ------------------------------
    def _insertAllSteps(self):
        # Insert processing steps
        self._insertFunctionStep(self.launchSegmentationStep, needsGPU=True, interactive=True)

    # --------------------------- STEPS functions -----------------------------
    def launchSegmentationStep(self):
        tomoList = []
        for tomo in self.inputTomograms.get().iterItems():
            tomogram = tomo.clone()
            tomoList.append(tomogram)

        tomoProvider = NnInteractiveTomogramProvider(tomoList, self._getExtraPath())
        nnInteractiveDialogCallingTime = datetime.datetime.now()

        self.dlg = NnInteractiveTomoDialog(None, protocol=self, provider=tomoProvider)

    def createOutputStep(self):
        pass

    # --------------------------- INFO functions -----------------------------------

    def _summary(self):
        """ Summarize what the protocol has done"""
        summary = []

        if self.isFinished():
            summary.append(f"This protocol has printed *{self.message}* {self.times} times.")
        return summary

    def _methods(self):
        methods = []

        if self.isFinished():
            methods.append(f"{self.message} has been printed in this run {self.times} times.")
            if self.previousCount.hasPointer():
                methods.append("Accumulated count from previous runs were %i."
                               " In total, %s messages has been printed."
                               % (self.previousCount, self.count))
        return methods
