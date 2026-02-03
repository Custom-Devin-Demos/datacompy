#
# Copyright 2025 Capital One Services, LLC
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

"""
Audit logging module for datacompy.

This module provides audit logging functionality to track security-relevant
and business-critical actions such as DataFrame comparisons, report generation,
data merge operations, and comparison result exports.
"""

import json
import logging
from datetime import datetime, timezone
from typing import Any, Dict

import numpy as np

_audit_logger = logging.getLogger("audit")


class _AuditJSONEncoder(json.JSONEncoder):
    """Custom JSON encoder that handles numpy types."""

    def default(self, obj: Any) -> Any:
        if isinstance(obj, np.bool_ | np.integer | np.floating):
            return obj.item()
        if isinstance(obj, np.ndarray):
            return obj.tolist()
        return super().default(obj)


def log_audit_event(
    actor: str,
    action: str,
    resource: str,
    outcome: str,
    metadata: Dict[str, Any] | None = None,
) -> None:
    """Log an audit event with standardized schema.

    Parameters
    ----------
    actor : str
        The entity performing the action. For library usage, this is typically
        "system" or the calling module name.
    action : str
        Verb describing the operation (e.g., DATAFRAME_COMPARISON_STARTED,
        REPORT_GENERATED, DATA_MERGE_COMPLETED).
    resource : str
        What was affected (e.g., "compare:pandas", "report:html").
    outcome : str
        The result of the action: "success" or "failure".
    metadata : dict, optional
        Additional context for the audit event. Should not contain sensitive
        data such as passwords, tokens, or PII.

    Examples
    --------
    >>> log_audit_event(
    ...     actor="system",
    ...     action="DATAFRAME_COMPARISON_STARTED",
    ...     resource="compare:pandas",
    ...     outcome="success",
    ...     metadata={"df1_name": "df1", "df2_name": "df2", "row_count": 1000}
    ... )
    """
    event = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "actor": actor,
        "action": action,
        "resource": resource,
        "outcome": outcome,
        "metadata": metadata or {},
    }
    _audit_logger.info(json.dumps(event, cls=_AuditJSONEncoder))
