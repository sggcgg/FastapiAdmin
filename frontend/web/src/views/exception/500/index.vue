<!-- 500页面 -->
<template>
  <FaException
    :data="{
      title: '500',
      desc: $t('exceptionPage.500'),
      btnText: $t('exceptionPage.gohome'),
      imgUrl,
    }"
  />
</template>

<script setup lang="ts">
// 路由切换到 500 时显示服务异常提示及可用的导航操作。

import imgUrl from "@imgs/svg/500.svg";
defineOptions({ name: "Exception500" });
</script>
