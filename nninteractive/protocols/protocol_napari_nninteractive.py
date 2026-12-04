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
import logging
import os

from enum import Enum

from nninteractive.viewers.NnInteractiveItemProvider import NnInteractiveItemProvider
from pwem.objects import Image
from pyworkflow.constants import BETA
import pyworkflow.protocol.params as params
from pyworkflow.utils import Message, cyanStr
from pyworkflow.object import Integer
from pwem.protocols import EMProtocol
from tomo.objects import SetOfTomoMasks, TomoMask
from nninteractive.viewers.views_tkinter_tree import NnInteractiveTomoDialog
from pyworkflow.protocol import GPU_LIST
from pyworkflow.gui.dialog import askYesNo

logger = logging.getLogger(__name__)


class Napari_nnInteractive_output(Enum):
    masks = SetOfTomoMasks


class ProtNapari_nnInteractive(EMProtocol):
    """
    Napari plugin for nnInteractive for manual 3D segmentation
    """
    _label = 'Manual 3D segmentation'
    _possibleOutputs = Napari_nnInteractive_output
    _devStatus = BETA
    _program = 'napari-nninteractive'

    def __init__(self, **kwargs):
        super().__init__(**kwargs)

    # -------------------------- DEFINE param functions ----------------------
    def _defineParams(self, form):
        form.addSection(label=Message.LABEL_INPUT)
        form.addParam('inputSet', params.PointerParam, label="Input Data", important=True,
                      pointerClass='SetOfTomograms,SetOfTomoMasks',
                      help='You can either select the tomogram to be used during segmentation or a mask to refine.')
        # form.addParam('inputMasks', params.PointerParam, label="Input Masks (opt.)", allowsNull=True,
        #              pointerClass='SetOfTomoMasks',
        #             help='Optionally select a mask you want to refine. ')

        form.addHidden(GPU_LIST, params.StringParam,
                       default='0',
                       label="Choose GPU IDs",
                       help=""
                       )


    # --------------------------- INSERT step functions ------------------------------
    def _insertAllSteps(self):
        # Insert processing steps
        self._initialize()
        self._insertFunctionStep(self.launchSegmentationStep, needsGPU=True, interactive=True)
        self._insertFunctionStep(self.createOutputStep, needsGPU=False)

    # --------------------------- STEPS functions -----------------------------
    def _initialize(self):
        self.itemList = []
        for item in self.inputSet.get().iterItems():
            item = item.clone()
            self.itemList.append(item)

    def launchSegmentationStep(self):

        provider = NnInteractiveItemProvider(self.itemList, self._getExtraPath())
        self.dlg = NnInteractiveTomoDialog(None, protocol=self, provider=provider)

        # Open dialog to request confirmation to create output
        import tkinter as tk
        frame = tk.Frame()
        if askYesNo(Message.TITLE_SAVE_OUTPUT, Message.LABEL_SAVE_OUTPUT, frame):
            self.createOutputStep()

    def createOutputStep(self):
        logger.info(cyanStr(f' Creating the masks...'))
        inSet = self.inputSet.get()
        outMasks = SetOfTomoMasks.create(self._getPath(), template='tomomasks%s.sqlite')
        outMasks.copyInfo(inSet)
        provider = NnInteractiveItemProvider(self.itemList, self._getExtraPath())

        for item in inSet:
            maskPath = self._getExtraPath(f'{item.getTsId()}_mask.mrc')
            if not os.path.exists(maskPath):
                continue
            mask = TomoMask()
            mask.copyInfo(item)
            mask.setVolName(provider.getTomoPath(item))  # Set the reference tomogram file for the current tomoMask
            mask.setLocation(maskPath)
            mask.setSamplingRate(item.getSamplingRate())
            outMasks.append(mask)

        if outMasks.getSize() == 0:
            raise Exception('No masks generated.')

        self._defineOutputs(**{self._possibleOutputs.masks.name: outMasks})
        self._defineSourceRelation(self.inputSet, outMasks)

    # --------------------------- INFO functions -----------------------------------

    def _summary(self):
        """ Summarize what the protocol has done"""
        summary = []

        if self.masks:
            nMasks = self.masks.getSize()
            nInput = self.inputSet.get().getSize()
            summary.append(f"{nMasks} masks of {nInput} input segmented with nnInteractive.")
        else:
            summary.append('No mask generated yet.')

        return summary

    def _validate(self):
        errors = []
        inputSet = self.inputSet.get()
        if isinstance(inputSet, SetOfTomoMasks):
            for mask in inputSet.iterItems():
                if not os.path.exists(mask.getVolName()):
                    errors.append(f"Tomogram not found for mask {mask.getFileName()}: "
                                  f"{mask.getVolName()}")
        return errors
