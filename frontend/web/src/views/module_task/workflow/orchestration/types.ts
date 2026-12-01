// 声明或汇出画布任务编排相关类型与取值约定，供调用方和编译器使用。

import type { ConditionConfig, OrchestrationNodeKind } from "@/api/module_task/orchestration";

export interface PaletteItem {
  kind: OrchestrationNodeKind;
  label: string;
  description: string;
  icon: string;
  handler?: string;
  params?: Record<string, unknown>;
  condition?: ConditionConfig;
  disabled?: boolean;
}

export interface PaletteGroup {
  key: string;
  label: string;
  items: PaletteItem[];
}

export interface RunStatusMeta {
  label: string;
  type: "success" | "warning" | "danger" | "info";
}

export interface OrchNode {
  id: string;
  type: string;
  position: { x: number; y: number };
  data: import("@/api/module_task/orchestration").OrchestrationNodeData;
  selected?: boolean;
}

export interface OrchEdge {
  id: string;
  source: string;
  target: string;
  sourceHandle?: string | null;
  label?: string;
  type?: string;
  markerEnd?: string;
  animated?: boolean;
  style?: Record<string, string | number>;
}
