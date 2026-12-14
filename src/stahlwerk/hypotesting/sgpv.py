#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Functions for calculating second-generation p-values (SGPVs).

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

import stahlwerk.ci

def sgpv(ci, null):
    null_length = null[1] - null[0]
    ci_length = ci[1] - ci[0]
    if ci[0] > null[1] or ci[1] < null[0]:
        intersection = 0
    elif ci[0] < null[0] and ci[1] > null[1]:
        intersection = null_length
    elif ci[0] < null[0]:
        intersection = ci[1] - null[0]
    elif ci[1] > null[1]:
        intersection = null[1] - ci[0]
    else:
        intersection = ci_length
    if ci_length > 2 * null_length:
        return 1/2 * intersection / null_length
    else:
        return intersection / ci_length

def median_difference33333(x, y, null, confidence_level=0.95):
    ci = stahlwerk.ci.median_difference_ci(x, y, confidence_level)
    if isinstance(null, (float, int)):
        null = (-abs(null), abs(null))
    return sgpv(ci, null)