# 定义画布任务编排的请求、校验或响应结构。控制器用于解析参数和声明响应，服务用于转换数据。本文件的入口可从 PositionSchema、ConditionSchema 看起。

from typing import Any, Literal

from pydantic import BaseModel, ConfigDict, Field, field_validator

from app.core.base_schema import BaseQueryParam, BaseSchema

NodeType = Literal["start", "handler", "condition", "end"]
ConditionOperator = Literal["eq", "ne", "gt", "gte", "lt", "lte", "contains"]


class PositionSchema(BaseModel):
    x: float = 0
    y: float = 0


class ConditionSchema(BaseModel):
    """表达对上游输出中某个值的判断。

    例如 field=data.count、operator=gte、value=10 表示读取嵌套计数并比较。
    """
    field: str = Field(..., min_length=1, max_length=120, description="从上游结果读取的字段路径，如 status / data.id")
    operator: ConditionOperator = "eq"
    value: Any = None

    @field_validator("field")
    @classmethod
    def _strip_field(cls, value: str) -> str:
        text = value.strip()
        if not text:
            raise ValueError("判断字段不能为空")
        return text


class NodeDataSchema(BaseModel):
    model_config = ConfigDict(extra="ignore")

    label: str = Field(default="未命名节点", max_length=64)
    handler: str | None = Field(default=None, max_length=120, description="内置处理器 key")
    params: dict[str, Any] = Field(default_factory=dict)
    condition: ConditionSchema | None = None
    description: str | None = Field(default=None, max_length=500)


class GraphNodeSchema(BaseModel):
    id: str = Field(..., min_length=1, max_length=64)
    type: NodeType
    position: PositionSchema = Field(default_factory=PositionSchema)
    data: NodeDataSchema = Field(default_factory=NodeDataSchema)

    @field_validator("id")
    @classmethod
    def _valid_id(cls, value: str) -> str:
        text = value.strip()
        if not text:
            raise ValueError("节点 ID 不能为空")
        return text


class GraphEdgeSchema(BaseModel):
    id: str = Field(..., min_length=1, max_length=64)
    source: str = Field(..., min_length=1, max_length=64)
    target: str = Field(..., min_length=1, max_length=64)
    sourceHandle: str | None = Field(default=None, description="条件节点的 true/false 出口")
    label: str | None = None


class GraphSchema(BaseModel):
    """描述画布的节点和连线形状。

    边引用的是画布节点 ID。例如引用了不存在的 ID，可以通过字段校验，再由执行器检查跨节点关系。
    """
    nodes: list[GraphNodeSchema] = Field(default_factory=list)
    edges: list[GraphEdgeSchema] = Field(default_factory=list)


class OrchestrationCreateSchema(BaseModel):
    name: str = Field(..., min_length=1, max_length=64)
    description: str | None = Field(default=None, max_length=500)
    graph: GraphSchema = Field(default_factory=GraphSchema)
    status: int = Field(default=0, ge=0, le=1)

    @field_validator("name")
    @classmethod
    def _strip_name(cls, value: str) -> str:
        text = value.strip()
        if not text:
            raise ValueError("编排名称不能为空")
        return text


class OrchestrationUpdateSchema(OrchestrationCreateSchema):
    """编辑时回传读取到的版本，供服务比较是否已被他人保存。"""
    rev: int | None = Field(default=None, ge=0, description="乐观锁版本")


class OrchestrationQueryParam(BaseQueryParam):
    name: str | None = Field(default=None, description="编排名称", json_schema_extra={"q": "like"})
    status: int | None = Field(default=None, ge=0, le=1)


class OrchestrationListItemSchema(BaseSchema):
    name: str
    description: str | None = None
    status: int = 0
    node_count: int = 0
    edge_count: int = 0
    last_run_at: Any = None
    last_run_status: str | None = None
    rev: int = 0


class OrchestrationDetailSchema(OrchestrationListItemSchema):
    graph: GraphSchema


class RunNodeResultSchema(BaseModel):
    id: str
    label: str
    type: NodeType
    status: str
    output: Any = None
    error: str | None = None
    duration_ms: int = 0


class OrchestrationRunResultSchema(BaseModel):
    run_id: int
    orchestration_id: int
    status: str
    duration_ms: int
    nodes: list[RunNodeResultSchema]
    logs: list[str]
    error: str | None = None
    started_at: Any = None
    ended_at: Any = None


class OrchestrationRunRecordSchema(BaseSchema):
    orchestration_id: int
    orchestration_name: str
    status: str
    node_results: list = Field(default_factory=list)
    logs: list = Field(default_factory=list)
    error: str | None = None
    duration_ms: int | None = None
    started_at: Any = None
    ended_at: Any = None
