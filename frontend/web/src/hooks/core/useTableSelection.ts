// 保存选中行及其主键集合，供批量操作使用。

import type { ComputedRef, Ref } from "vue";

/**
 * 表格多选状态管理
 *
 * @example
 * ```ts
 * const { selectedRows, selectedIds, batchDeleting, onTableSelectionChange } =
 *   useTableSelection<DictTable>();
 * ```
 */
export function useTableSelection<T extends object>() {
  const selectedRows = ref<T[]>([]) as Ref<T[]>;
  // 展示和批量接口使用不同形状。例如选中两行时保留整行供页面显示，批量删除只取两条 ID。
  const selectedIds = computed(() =>
    selectedRows.value
      .map((r) => (r as Record<string, unknown>).id)
      .filter((id): id is number => id != null && !Number.isNaN(id))
  ) as ComputedRef<number[]>;
  const batchDeleting = ref(false);

  function onTableSelectionChange(rows: T[]) {
    selectedRows.value = rows;
  }

  function clearSelection() {
    selectedRows.value = [];
  }

  return {
    selectedRows,
    selectedIds,
    batchDeleting,
    onTableSelectionChange,
    clearSelection,
  };
}
