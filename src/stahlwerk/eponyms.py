#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Tools for finding Stahlwerk functions based on common eponyms.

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

from rapidfuzz.process import extract

import stahlwerk

eponyms_for_functions = {
    stahlwerk.hypotesting.ranksum_u: ['mann whitney u test', 'wilcoxon rank sum test'],
    stahlwerk.icc.nonparametric_icc: ['rothery intra class correlation']
    }

functions_for_eponyms = {epo: func for func in eponyms_for_functions for epo in
                         eponyms_for_functions[func]}

eponyms = list(functions_for_eponyms.keys())

def search(query, limit=3):
    return [(functions_for_eponyms[epo], epo) for (epo, _, _) in extract(query,
        eponyms, processor=lambda x: x.lower(), limit=limit)]