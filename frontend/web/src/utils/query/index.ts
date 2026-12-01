// 规范查询参数和导出条件，处理空筛选及分页字段移除。

/**
 * 清理查询参数中的空数组字段，避免将 [] 传给后端
 *
 * @example
 * ```ts
 * const query = cleanEmptyArrayParams(searchParams, ["created_time", "updated_time"]);
 * // { created_time: [], ... } → { created_time: undefined, ... }
 * ```
 */
export function cleanEmptyArrayParams<T extends Record<string, unknown>>(
  params: T,
  arrayKeys: string[] = ["created_time", "updated_time"]
): T {
  const p = { ...params } as Record<string, unknown>;
  for (const key of arrayKeys) {
    if (Array.isArray(p[key]) && (p[key] as unknown[]).length === 0) {
      p[key] = undefined;
    }
  }
  return p as T;
}

/**
 * 生成覆盖当前筛选范围的导出参数。
 * 例如列表位于第 3 页且状态为启用，导出保留状态条件并移除页码和每页条数。
 */
export function stripPaginationParams<T extends Record<string, unknown>>(
  params: T,
  pagKeys: string[] = ["current", "size", "page_no", "page_size"]
): Record<string, unknown> {
  const p = { ...(params as object) } as Record<string, unknown>;
  for (const key of pagKeys) {
    delete p[key];
  }
  return p;
}
