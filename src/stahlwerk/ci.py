#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Functions for calculating confidence intervals.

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

import scipy.stats

def quantile_ci(data, quantile, confidence):
    b = scipy.stats.binom(len(data), quantile)
    q = 1 - confidence
    k = b.ppf(q=q)
    data2 = sorted(data)
    CI_lo = data2[int(k) - 1]
    CI_hi = data2[int(len(data) - k) - 1]
    return CI_lo, CI_hi

def median_difference_ci(data1, data2, confidence):
    lo1, hi1 = quantile_ci(data1, 0.5, confidence)
    lo2, hi2 = quantile_ci(data2, 0.5, confidence)
    # If the data are not independent of each other, this will overestimate the uncertainty.
    # That's more honest than underestimating it.
    return lo1 - hi2, hi1 - lo2

def iqr_ci(data, confidence):
    lo1, hi1 = quantile_ci(data, 0.25, confidence)
    lo3, hi3 = quantile_ci(data, 0.75, confidence)
    # If the data are not independent of each other, this will overestimate the uncertainty.
    # That's more honest than underestimating it.
    return lo3 - hi1, hi3 - lo1