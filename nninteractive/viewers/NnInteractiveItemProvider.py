# **************************************************************************
# *
# * Authors:    Scipion Team (scipion@cnb.csic.es)
# *
# *  BCU, Centro Nacional de Biotecnologia, CSIC
# *
# * This program is free software you can redistribute it and/or modify
# * it under the terms of the GNU General Public License as published by
# * the Free Software Foundation either version 2 of the License, or
# * (at your option) any later version.
# *
# * This program is distributed in the hope that it will be useful,
# * but WITHOUT ANY WARRANTY without even the implied warranty of
# * MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# * GNU General Public License for more details.
# *
# * You should have received a copy of the GNU General Public License
# * along with this program if not, write to the Free Software
# * Foundation, Inc., 59 Temple Place, Suite 330, Boston, MA
# * 02111-1307  USA
# *
# *  All comments concerning this program package may be sent to the
# *  e-mail address 'scipion@cnb.csic.es'
# *
# **************************************************************************
import os

from tomo.objects import TomoMask
from tomo.viewers.views_tkinter_tree import TomogramsTreeProvider


class NnInteractiveItemProvider(TomogramsTreeProvider):

    def __init__(self, itemList, path, mode=None):
        super().__init__(itemList, path, mode)

    def getTomoPath(self, item):
        if isinstance(item, TomoMask):
            return os.path.abspath(item.getVolName())
        return os.path.abspath(item.getFileName())

    def getInputMaskPath(self, item):
        if isinstance(item, TomoMask):
            return os.path.abspath(item.getFileName())
        return None

    def getColumns(self):
        return [('TomoId', 200), ("Mask", 250), ('Status', 150)]

    def getItemId(self, item):
        return os.path.splitext(os.path.basename(self.getTomoPath(item)))[0]

    def getMaskPath(self, item):
        return os.path.join(self._path, f'{self.getItemId(item)}_mask.mrc')

    def getObjectInfo(self, item):
        mask = os.path.exists(self.getMaskPath(item))
        resDict = {'key': self.getItemId(item),
                   'values': (f'{item.getTsId()}_mask.mrc' if mask else '-', 'TO DO' if not mask else 'DONE'),
                   'tags': 'done' if mask else 'pending'}

        return resDict
