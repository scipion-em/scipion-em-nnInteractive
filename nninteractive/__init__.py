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
import os
import pyworkflow.utils as pwutils
import pwem
from pyworkflow import TOMO

from nninteractive.constants import *

__version__ = "3.0.0"  # plugin version
_logo = "icon.png"
_references = ['isensee2025nninteractive']


class Plugin(pwem.Plugin):
    _homeVar = NNINTERACTIVE_HOME
    _pathVars = [NNINTERACTIVE_HOME]
    _supportedVersions = [V2_7_1]
    _url = "https://github.com/scipion-em/scipion-em-nninteractive"
    _processingField = [TOMO]

    @classmethod
    def _defineVariables(cls):
        cls._defineVar(NNINTERACTIVE_ENV_ACTIVATION, NNINTERACTIVE_DEFAULT_ACTIVATION_CMD)
        cls._defineEmVar(NNINTERACTIVE_HOME, NNINTERACTIVE + '-' + NNINTERACTIVE_DEFAULT_VERSION)

    @classmethod
    def getNnInteractiveEnvActivation(cls):
        return cls.getVar(NNINTERACTIVE_ENV_ACTIVATION)

    @classmethod
    def getEnviron(cls):
        """ Setup the environment variables needed to launch my program. """
        environ = pwutils.Environ(os.environ)

        # ...

        return environ

    @classmethod
    def getDependencies(cls):
        # try to get CONDA activation command
        condaActivationCmd = cls.getCondaActivationCmd()
        neededProgs = []
        if not condaActivationCmd:
            neededProgs.append('conda')
        return neededProgs


    @classmethod
    def defineBinaries(cls, env):
        NNINTERACTIVE_INSTALLED = f'{NNINTERACTIVE}_{NNINTERACTIVE_DEFAULT_VERSION}_installed'
        installationCmd = cls.getCondaActivationCmd()

        # Create the environment
        installationCmd += f'conda create -n {NNINTERACTIVE_ENV_NAME} python={PYTHON_VERSION} -y &&'

        # Activate new environment
        installationCmd += f'conda activate {NNINTERACTIVE_ENV_NAME} &&'

        # Install Napari
        installationCmd += f'pip install {NAPARI}[all] &&'

        # # Install napari-mrcfile-reader
        # installationCmd += f'pip install napari-mrcfile-reader && '

        # Install pytorch (local inference + server,needs an NVIDIA GPU)
        installationCmd += f'pip3 install torch torchvision --index-url {DEFAULT_TORCH_INDEX} &&'

        # Add the [local] extra (pulls the full nnInteractive backend + nnU-Net):
        installationCmd += f'pip install "{NAPARI}-nninteractive[local]" &&'

        # Flag installation finished
        installationCmd += f'touch {NNINTERACTIVE_INSTALLED}'

        # Checkpoint
        NNINTERACTIVE_commands = [(installationCmd, NNINTERACTIVE_INSTALLED)]

        env.addPackage(NNINTERACTIVE,
                       version=NNINTERACTIVE_DEFAULT_VERSION,
                       tar='void.tgz',
                       commands=NNINTERACTIVE_commands,
                       neededProgs=cls.getDependencies(),
                       default=True)

    @classmethod
    def runNnInteractive(cls, protocol, program, args, cwd=None, numberOfMpi=1, useGpu: bool = True):
        """ Run nninteractive command from a given protocol. """
        cmd = cls.getCondaActivationCmd() + " "
        cmd += cls.getNnInteractiveEnvActivation()
        cmd += f" && CUDA_VISIBLE_DEVICES=%(GPU)s {program} " if useGpu else f" && {program} "

        protocol.runJob(cmd, args, env=cls.getEnviron(), cwd=cwd, numberOfMpi=numberOfMpi)
