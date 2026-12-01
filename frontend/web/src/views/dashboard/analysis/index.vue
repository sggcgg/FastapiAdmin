<template>
  <OnlineUsers />
</template>

<script setup lang="ts">
// 把分析指标与图表组件拼成分析仪表盘，适合从页面的图表数据与卡片配置开始读。

import OnlineUsers from "@views/module_monitor/online/index.vue";

defineOptions({ name: "DashboardAnalysis" });
</script>
