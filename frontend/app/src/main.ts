// 创建前端应用并安装路由、状态与其他插件，之后由 App.vue 承载实际页面。

import { createSSRApp } from 'vue'
import App from './App.vue'
import i18n from './locales'
import router from './router/index.js'
import 'uno.css'

const pinia = createPinia()
pinia.use(persistPlugin)
export function createApp() {
  // uni-app 平台入口负责装配应用。往下读 router/index.ts 可看到首次跳转如何检查登录。
  const app = createSSRApp(App)
  app.use(router)
  app.use(pinia)
  app.use(i18n)
  return {
    app,
  }
}
