// 注册项目的 VitePress 主题、自定义布局及组件。

import type { Theme } from 'vitepress'
import DefaultTheme from 'vitepress/theme'
import Layout from './Layout.vue'
import { setupPageEnhance } from './setup'
import './styles/index.css'
import './styles/brand-tokens.generated.css'

export default {
  extends: DefaultTheme,
  Layout,
  setup: () => setupPageEnhance()
} satisfies Theme