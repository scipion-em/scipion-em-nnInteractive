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

NNINTERACTIVE = 'nnInteractive'
NAPARI = 'napari'
NNINTERACTIVE_HOME = "NNINTERACTIVE_HOME"

# Supported versions
V2_7_1= '2.7.1'
V3_12 = '3.12'
NNINTERACTIVE_DEFAULT_VERSION = V2_7_1
PYTHON_VERSION = V3_12
DEFAULT_TORCH_INDEX = 'https://download.pytorch.org/whl/cu126'


NNINTERACTIVE_ENV_NAME = f'{NNINTERACTIVE}-{NNINTERACTIVE_DEFAULT_VERSION}'
NNINTERACTIVE_ENV_ACTIVATION = 'NNINTERACTIVE_ENV_ACTIVATION'
NNINTERACTIVE_DEFAULT_ACTIVATION_CMD = f'conda activate {NNINTERACTIVE_ENV_NAME}'
