<!-- 403页面 -->
<template>
  <FaException
    :data="{
      title: '403',
      desc: $t('exceptionPage.403'),
      btnText: $t('exceptionPage.gohome'),
      imgUrl,
    }"
  />
</template>

<script setup lang="ts">
// 路由切换到 403 时显示无权限提示及可用的导航操作。

import imgUrl from "@imgs/svg/403.svg";
defineOptions({ name: "Exception403" });
</script>
