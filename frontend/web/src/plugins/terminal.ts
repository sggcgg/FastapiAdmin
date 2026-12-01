// 提供终端展示所需的依赖入口，便于相关界面共享配置。

import type { App } from "vue";
import { createTerminal } from "vue-web-terminal";

/** vue-web-terminal：注册全局终端组件 */
export function initTerminal(app: App<Element>): void {
  app.use(createTerminal());
}
