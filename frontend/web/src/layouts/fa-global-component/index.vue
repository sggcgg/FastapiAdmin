<!-- 全局组件 -->
<template>
  <component
    v-for="componentConfig in enabledComponents"
    :key="componentConfig.key"
    :is="componentConfig.component"
  />
</template>

<script setup lang="ts">
// 集中挂载跨页面使用的界面组件。

import { getEnabledGlobalComponents } from "@/config/modules/component";
defineOptions({ name: "FaGlobalComponent" });
const enabledComponents = computed(() => getEnabledGlobalComponents());
</script>
