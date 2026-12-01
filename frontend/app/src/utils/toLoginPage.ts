// 统一小程序跳转登录页，调用方按是否需要保留导航栈选择跳转方式。

// navigateTo 保留来源页，例如主动打开登录时可以返回。
// reLaunch 重建页面栈，用于会话失效后移除原来的受保护页面栈。
export function toLoginPage(
  options: { mode?: 'navigateTo' | 'reLaunch' } = {},
) {
  const { mode = 'navigateTo' } = options

  if (mode === 'reLaunch') {
    uni.reLaunch({
      url: '/pages/login/index',
    })
  }
  else {
    uni.navigateTo({
      url: '/pages/login/index',
    })
  }
}
