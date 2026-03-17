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

"""Audit logging for security-relevant and business-critical actions."""

import json
import logging
from datetime import datetime, timezone

_audit_logger = logging.getLogger("datacompy.audit")


def log_audit_event(
    actor: str,
    action: str,
    resource: str,
    outcome: str,
    metadata: dict | None = None,
) -> None:
    """Log an audit event with a structured JSON payload.

    Parameters
    ----------
    actor : str
        The user or system component performing the action.
    action : str
        A verb describing the operation (e.g., DATAFRAME_COMPARE).
    resource : str
        What was affected (e.g., compare:df1_vs_df2).
    outcome : str
        Either "success" or "failure".
    metadata : dict, optional
        Additional context for the event.
    """
    event = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "actor": actor,
        "action": action,
        "resource": resource,
        "outcome": outcome,
        "metadata": metadata or {},
    }
    _audit_logger.info(json.dumps(event))
