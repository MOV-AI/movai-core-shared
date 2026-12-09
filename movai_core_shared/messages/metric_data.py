"""Copyright (C) Mov.ai  - All Rights Reserved
Unauthorized copying of this file, via any medium is strictly prohibited
Proprietary and confidential

Developers:
- Erez Zomer (erez@mov.ai) - 2023

"""
from typing import List
from typing import Literal
from typing import Optional

from pydantic import BaseModel
from pydantic import model_validator

from movai_core_shared.consts import (
    LOGS_INFLUX_DB,
    METRICS_INFLUX_DB,
    PLATFORM_ALERTS_INFLUX_DB,
    PLATFORM_METRICS_INFLUX_DB,
)
from movai_core_shared.messages.general_data import Request
from movai_core_shared.messages.log_data import LogFields, LogTags


class MetricData(BaseModel):
    """Metrics data.

    Attributes:
        measurement (str): The name of the measurement.
        db_name (Literal[METRICS_INFLUX_DB, PLATFORM_METRICS_INFLUX_DB]): The database name.
        metric_fields (Optional[dict]): Measurement fields.
        metric_tags (Optional[dict]): Measurement tags.

    """

    measurement: str
    db_name: Literal[
        Literal[METRICS_INFLUX_DB],
        Literal[PLATFORM_METRICS_INFLUX_DB],
        Literal[PLATFORM_ALERTS_INFLUX_DB],
    ] = METRICS_INFLUX_DB
    metric_fields: Optional[dict] = None
    metric_tags: Optional[dict] = None


class MetricRequest(Request):
    req_data: MetricData


class QueryData(BaseModel):
    fromDate: Optional[int] = None
    toDate: Optional[int] = None
    robot: Optional[str] = None
    level: Optional[str] = None
    service: Optional[str] = None
    tag: Optional[str] = None
    message: Optional[str] = None
    name: Optional[List[str]] = None

    limit: int
    offset: int

    order_by: str = "time"
    order_dir: str = "DESC"


class MetricQueryData(BaseModel):
    measurement: str
    query_data: QueryData
    count_field: Optional[str] = None
    db_name: Literal[
        Literal[LOGS_INFLUX_DB],
        Literal[METRICS_INFLUX_DB],
        Literal[PLATFORM_METRICS_INFLUX_DB],
        Literal[PLATFORM_ALERTS_INFLUX_DB],
    ] = None


class MetricQueryRequest(Request):
    req_data: MetricQueryData


class GenericQueryResponse(BaseModel):
    """Respone for MetricQueryRequest.

    Attributes:
        success (bool): Indicates if the query was successful.
        results (dict): The results of the query.
        error (Optional[str]): Error message if the query failed.
        reason (Optional[str]): Reason for failure, if applicable.

    """

    success: bool
    error: Optional[str] = None
    reason: Optional[str] = None


class LogQueryContent(LogFields, LogTags):
    time: int


class LogQueryData(BaseModel):
    limit: int
    offset: int
    # the logs are queried without a count, then it is the number of logs returned
    count: int
    data: List[LogQueryContent]

    @model_validator(mode="before")
    @classmethod
    def default_count(cls, values):
        """Sets count to the number of logs returned when the server sent none."""
        if isinstance(values, dict) and values.get("count") is None:
            values = {**values, "count": len(values.get("data") or [])}
        return values


class MetricQueryResponse(GenericQueryResponse):
    results: dict


class LogQueryResponse(GenericQueryResponse):
    results: LogQueryData


class AlertQueryContent(BaseModel):
    time: int
    activation_date: str
    alert_id: str
    args: str
    deactivation_date: str
    deactivation_type: str
    fleet: str
    id: str
    robot: str
    service: str


class AlertQueryData(BaseModel):
    limit: int
    offset: int
    count: int
    data: List[AlertQueryContent]


class AlertQueryResponse(GenericQueryResponse):
    results: AlertQueryData
