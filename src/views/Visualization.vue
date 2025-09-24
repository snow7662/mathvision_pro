<template>
  <div class="min-h-screen bg-gray-50">
    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
      <!-- 页面标题 -->
      <div class="mb-8">
        <h1 class="text-3xl font-bold text-gray-900 mb-2">数据可视化</h1>
        <p class="text-gray-600">强大的数学函数绘图和数据可视化工具</p>
      </div>

      <div class="flex flex-col lg:flex-row gap-8">
        <!-- 左侧导航菜单 -->
        <div class="lg:w-64 flex-shrink-0">
          <div class="bg-white rounded-lg shadow-sm border p-4">
            <h2 class="text-lg font-semibold text-gray-900 mb-4">可视化模块</h2>
            <nav class="space-y-2">
              <router-link
                to="/visualization/function"
                class="flex items-center px-3 py-2 text-sm font-medium rounded-md transition-colors"
                :class="$route.path === '/visualization/function' ? 'bg-primary-100 text-primary-700' : 'text-gray-700 hover:bg-gray-100'"
              >
                <svg class="w-4 h-4 mr-3" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M13 7h8m0 0v8m0-8l-8 8-4-4-6 6" />
                </svg>
                函数绘图
              </router-link>

              <router-link
                to="/visualization/geometry"
                class="flex items-center px-3 py-2 text-sm font-medium rounded-md transition-colors"
                :class="$route.path === '/visualization/geometry' ? 'bg-primary-100 text-primary-700' : 'text-gray-700 hover:bg-gray-100'"
              >
                <svg class="w-4 h-4 mr-3" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19.428 15.428a2 2 0 00-1.022-.547l-2.387-.477a6 6 0 00-3.86.517l-.318.158a6 6 0 01-3.86.517L6.05 15.21a2 2 0 00-1.806.547M8 4h8l-1 1v5.172a2 2 0 00.586 1.414l5 5c1.26 1.26.367 3.414-1.415 3.414H4.828c-1.782 0-2.674-2.154-1.414-3.414l5-5A2 2 0 009 10.172V5L8 4z" />
                </svg>
                几何绘图
              </router-link>

              <router-link
                to="/visualization/statistics"
                class="flex items-center px-3 py-2 text-sm font-medium rounded-md transition-colors"
                :class="$route.path === '/visualization/statistics' ? 'bg-primary-100 text-primary-700' : 'text-gray-700 hover:bg-gray-100'"
              >
                <svg class="w-4 h-4 mr-3" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 19v-6a2 2 0 00-2-2H5a2 2 0 00-2 2v6a2 2 0 002 2h2a2 2 0 002-2zm0 0V9a2 2 0 012-2h2a2 2 0 012 2v10m-6 0a2 2 0 002 2h2a2 2 0 002-2m0 0V5a2 2 0 012-2h2a2 2 0 012 2v14a2 2 0 01-2 2h-2a2 2 0 01-2-2z" />
                </svg>
                统计图表
              </router-link>

              <router-link
                to="/visualization/3d"
                class="flex items-center px-3 py-2 text-sm font-medium rounded-md transition-colors"
                :class="$route.path === '/visualization/3d' ? 'bg-primary-100 text-primary-700' : 'text-gray-700 hover:bg-gray-100'"
              >
                <svg class="w-4 h-4 mr-3" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M20 7l-8-4-8 4m16 0l-8 4m8-4v10l-8 4m0-10L4 7m8 4v10M4 7v10l8 4" />
                </svg>
                3D可视化
              </router-link>
            </nav>
          </div>
        </div>

        <!-- 右侧可视化内容区域 -->
        <div class="flex-1">
          <div class="bg-white rounded-lg shadow-sm border">
            <router-view />
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
export default {
  name: 'Visualization'
}
</script>