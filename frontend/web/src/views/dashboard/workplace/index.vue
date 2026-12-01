<template>
  <ServerMonitor />
</template>

<script setup lang="ts">
// 组装工作台风格的指标与事件展示，公共卡片和图表在 components 中。

import ServerMonitor from "@views/module_monitor/server/index.vue";

defineOptions({ name: "DashboardWorkplace" });
</script>
