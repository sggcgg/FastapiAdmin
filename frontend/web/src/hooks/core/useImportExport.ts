// 管理导入和导出弹窗开关，实际文件读写由页面和弹窗处理。

import { ref } from "vue";

/**
 * 管理导入、导出弹窗各自的开关。
 * 例如点「导入」时只打开导入弹窗，上传、校验和刷新列表由页面和弹窗组件处理。
 */
export function useImportExport() {
  const importVisible = ref(false);
  const exportVisible = ref(false);

  return {
    importVisible,
    exportVisible,
    openImport: () => {
      importVisible.value = true;
    },
    openExport: () => {
      exportVisible.value = true;
    },
  };
}
