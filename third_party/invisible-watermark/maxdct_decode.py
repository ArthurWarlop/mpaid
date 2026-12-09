"""Decode path of invisible-watermark's dwtDct method (maxDct.py), vendored for MPAID.

Upstream: https://github.com/ShieldMnt/invisible-watermark, commit
68d0376d94a4701ed240af0841ec12e00676e325, imwatermark/maxDct.py (MIT, see LICENSE).
Only the decode path is copied: EmbedMaxDct.__init__, decode, decode_frame and
infer_dct_matrix, unchanged except for the class name. The embedding methods (encode,
encode_frame, diffuse_*) and the SVD variant are left out: MPAID is detection-only.
MPAID's watermark pass uses a vectorized equivalent; this file is the reference its tests
compare against.
"""

import numpy as np
import cv2
import pywt


class MaxDctDecoder(object):
    def __init__(self, watermarks=[], wmLen=8, scales=[0,36,36], block=4):
        self._watermarks = watermarks
        self._wmLen = wmLen
        self._scales = scales
        self._block = block

    def decode(self, bgr):
        (row, col, channels) = bgr.shape

        yuv = cv2.cvtColor(bgr, cv2.COLOR_BGR2YUV)

        scores = [[] for i in range(self._wmLen)]
        for channel in range(2):
            if self._scales[channel] <= 0:
                continue

            ca1,(h1,v1,d1) = pywt.dwt2(yuv[:row//4*4,:col//4*4,channel], 'haar')

            scores = self.decode_frame(ca1, self._scales[channel], scores)

        avgScores = list(map(lambda l: np.array(l).mean(), scores))

        bits = (np.array(avgScores) * 255 > 127)
        return bits

    def decode_frame(self, frame, scale, scores):
        (row, col) = frame.shape
        num = 0

        for i in range(row//self._block):
            for j in range(col//self._block):
                block = frame[i*self._block : i*self._block + self._block,
                              j*self._block : j*self._block + self._block]

                score = self.infer_dct_matrix(block, scale)
                #score = self.infer_dct_svd(block, scale)
                wmBit = num % self._wmLen
                scores[wmBit].append(score)
                num = num + 1

        return scores

    def infer_dct_matrix(self, block, scale):
        pos = np.argmax(abs(block.flatten()[1:])) + 1
        i, j = pos // self._block, pos % self._block

        val = block[i][j]
        if val < 0:
            val = abs(val)

        if (val % scale) > 0.5 * scale:
            return 1
        else:
            return 0
