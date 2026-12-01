// 声明或汇出数据库表导入、生成配置和源码生成相关类型与取值约定，供调用方和编译器使用。

/** 预览文件树节点 */
export interface TreeNode {
  label: string;
  /** 仅文件节点：完整生成路径（相对项目根），用于展示 */
  full_path?: string;
  content?: string;
  children?: TreeNode[];
}
