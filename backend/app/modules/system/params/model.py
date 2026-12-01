# 定义系统参数的 SQLAlchemy 存储结构，包括表字段、关系和约束。对外请求与响应字段看 schema.py。本文件的入口可从 ParamsModel 看起。

from sqlalchemy import Boolean, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column

from app.core.base_model import ModelMixin


class ParamsModel(ModelMixin):
    """系统参数表"""

    __tablename__: str = "sys_param"
    __table_args__: dict[str, str] = {"comment": "系统参数表"}

    config_name: Mapped[str] = mapped_column(String(64), nullable=False, index=True, comment="参数名称")
    config_key: Mapped[str] = mapped_column(String(500), nullable=False, index=True, comment="参数键名")
    config_value: Mapped[str | None] = mapped_column(Text, comment="参数键值")
    config_type: Mapped[bool] = mapped_column(Boolean, default=False, nullable=True, comment="系统内置(True:是 False:否)", index=True)
    status: Mapped[int] = mapped_column(Integer, default=0, nullable=False, comment="状态(0:启动 1:停用)")
    description: Mapped[str | None] = mapped_column(Text, default=None, nullable=True, comment="备注")
