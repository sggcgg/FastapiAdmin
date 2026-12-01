# 标记数据库与 Redis 健康检查的 Python 包，旁边的文件按接口、业务和数据访问职责组织。

from .controller import HealthRouter

__all__ = ["HealthRouter"]
