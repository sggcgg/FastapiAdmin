// 集中安装 Vue 自定义指令，使组件模板可以直接使用这些能力。

import type { App } from "vue";
import { setupHighlightDirective, type HighlightDirective } from "./business/highlight";
import { setupRippleDirective, type RippleDirective } from "./business/ripple";
import { hasPerm } from "./permission";

// 全局注册 directive
export function initGlobDirectives(app: App<Element>) {
  setupHighlightDirective(app); // 高亮指令
  setupRippleDirective(app); // 水波纹指令

  // 使 v-hasPerm 在所有组件中都可用
  app.directive("hasPerm", hasPerm);
}

export type { HighlightDirective, RippleDirective };
