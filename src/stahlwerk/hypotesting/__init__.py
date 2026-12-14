#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Wrappers for statistical test functions to include more output metrics.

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

import numpy as np
import scipy.statistics

def ranksum_u(x, y, **kwargs):
    res = scipy.stats.mannwhitneyu(x, y, **kwargs)
    if hasattr(res, 'zstatistic'):
        z = res.zstatistic
        r = z / np.sqrt(len(x) + len(y))
        d = abs(2 * r / np.sqrt(1 + r**2))
    else:
        z = np.nan
        d = np.nan
    return res.statistic, res.pvalue, z, d