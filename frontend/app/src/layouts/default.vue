<script lang="ts" setup>
// 提供小程序普通页面共用的外层布局。

const { enabled: watermarkEnabled, content: watermarkContent, color: watermarkColor } = useWatermark()
</script>

<script lang="ts">
export default {
  options: {
    addGlobalClass: true,
    virtualHost: true,
    styleIsolation: 'shared',
  },
}
</script>

<template>
  <slot />
  <wd-watermark
    v-if="watermarkEnabled"
    :content="watermarkContent"
    :color="watermarkColor"
    :width="130"
    :height="140"
    :opacity="0.08"
    layout="grid"
  />
</template>
