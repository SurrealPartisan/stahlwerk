#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Functions implementing intra-class correlation for different use cases.

Copyright 2026 Mieli "SurrealPartisan" Luukinen. Licensed under the Educational
Community License, Version 2.0 (the "License"); you may not use this file
except in compliance with the License. You may obtain a copy of the License at

http://opensource.org/licenses/ECL-2.0

 Unless required by applicable law or agreed to in writing, software
distributed under the License is distributed on an "AS IS" BASIS, WITHOUT
WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the
License for the specific language governing permissions and limitations under
the License.
"""

from multiprocessing import Process, Manager
from collections.abc import Sequence
from numbers import Real as RealNumber

try:
    notebook = get_ipython().__class__.__name__ == "ZMQInteractiveShell"
except NameError:
    notebook = False

if notebook:
    from tqdm.notebook import trange
else:
    from tqdm import trange

def icc_nonparametric(data: Sequence[Sequence[RealNumber]],
                      use_multiprocessing: bool = True,
                      use_tqdm: bool = False) -> float:
    """
    Nonparametric ICC for when observations are not matched between classes.

    Parameters
    ----------
    data : Sequence[Sequence[RealNumber]]
        A sequence containing a subsequence for the valus of each class.
    use_multiprocessing : bool, optional
        Whether to use multiprocessing for faster computation. The default is 
        True.
    use_tqdm : bool, optional
        Whether to use tqdm for real-time assessment of computation progress.
        The default is False.

    Returns
    -------
    icc : float
        A nonparametric measure of intra-class correlation.
    
    Notes
    -----
    Defined by P. Rothery in 1979 [1]_.
    
    References
    ----------
    .. [1] P. ROTHERY, A nonparametric measure of intraclass correlation,
       Biometrika, Volume 66, Issue 3, December 1979, Pages 629–639,
       https://doi.org/10.1093/biomet/66.3.629
    """

    k = len(data)
    if use_tqdm:
        alpharange = trange(k)
    else:
        alpharange = range(k)
    rankedlabels = [x[0] for x in sorted([(label, value) for label, sublist in enumerate(data) for value in sublist], key=lambda x: x[1])]
    N = len(rankedlabels)
    def C(alpha, out):
        n = len(data[alpha])
        R_alpha = [R for R, beta in enumerate(rankedlabels) if beta == alpha]
        out.append(1/2 * (N - n) * n * (n - 1) + 1/6 * n * (n**2 - 1) - 1/2 * sum([sum([abs(R_alpha[j] - R_alpha[i]) for j in range(n)]) for i in range(n)]))
    if use_multiprocessing:
        with Manager() as manager:
            C_alpha = manager.list()
            processes = []
            for alpha in alpharange:
                pr = Process(target=C, args=(alpha, C_alpha))
                pr.start()
                processes.append(pr)
            for pr in processes:
                pr.join()
                pr.close()
            C_alpha = list(C_alpha)
    else:
        C_alpha = []
        for alpha in alpharange:
            C(alpha, C_alpha)
    S3 = 0
    for alpha in range(k):
        n = len(data[alpha])
        S3 += 1/2 * n * (n-1) * (N - n)
    return sum(C_alpha) / S3